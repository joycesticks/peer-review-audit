"""Offline evidence preparation and validation for the two AI tasks. Never submits a job."""
import argparse
import base64
import io
import json
import re
from pathlib import Path
from retrieve import digest, require

ROOT = Path(__file__).resolve().parent
MODEL = "gpt-5.4-mini-2026-03-17"
SCHEMA = json.loads((ROOT / "response.schema.json").read_text(encoding="utf-8"))
TEXT = (ROOT / "model-instructions.txt").read_text(encoding="utf-8")
SHARED = TEXT.split("Shared instruction\n")[1].split("\nTask A")[0]
TASKS = {
    "A": TEXT.split("Task A •")[1].split("\nTask B")[0],
    "B": TEXT.split("Task B •")[1].split("\nQuality checks")[0],
}
KINDS = {"anchor", "review", "reply", "exchange", "article", "supplement", "deposit"}
A_KINDS = {"anchor", "review", "reply", "exchange"}


def code(s):
    return isinstance(s, str) and re.fullmatch("[A-Za-z0-9_-]{1,48}", s)


def schema_check(obj, spec):
    kind = spec["type"]
    if kind == "object":
        require(
            isinstance(obj, dict) and set(obj) == set(spec["required"]),
            "Missing or unexpected field",
        )
        for field, item in obj.items():
            schema_check(item, spec["properties"][field])
    elif kind == "array":
        require(isinstance(obj, list), "Expected list")
        for item in obj:
            schema_check(item, spec["items"])
    elif kind == "string":
        require(
            isinstance(obj, str) and ("enum" not in spec or obj in spec["enum"]),
            "Invalid text value",
        )
    else:
        raise ValueError("Unsupported schema type")


def read_pages(file, render=()):
    """Read permitted local PDFs or UTF-8 text. Form feeds split pages in text fixtures."""
    if file.suffix.lower() == ".txt":
        require(not render, "Page rendering is for PDFs")
        return [(s, None) for s in file.read_text(encoding="utf-8").split("\f")]
    require(file.suffix.lower() == ".pdf", "Use a PDF or verified text rendering")
    from pypdf import PdfReader
    import pypdfium2 as pdfium

    reader = PdfReader(file)
    require(not reader.is_encrypted, "Use an authorized accessible copy")
    out = []
    raster = pdfium.PdfDocument(str(file))
    try:
        require(
            all(isinstance(p, int) and 1 <= p <= len(reader.pages) for p in render),
            "Bad page number",
        )
        for i, page in enumerate(reader.pages, 1):
            try:
                txt = page.extract_text() or ""
            except Exception:
                txt = ""
            image = None
            # Resource lists can include unused images. Err toward rendering. Mark vector plots manually.
            if i in render or len(txt.strip()) < 80 or len(page.images):
                image_bytes = io.BytesIO()
                page_image = raster[i - 1]
                bitmap = page_image.render(scale=1.8)
                bitmap.to_pil().convert("RGB").save(image_bytes, format="PNG")
                image = base64.b64encode(image_bytes.getvalue()).decode("ascii")
            out.append((txt, image))
    finally:
        raster.close()
    return out


def prepare(row, root, task):
    fields = {"record_id", "documents", "complete"} | (
        {"lock_sha256", "request_locator"} if task == "B" else set()
    )
    require(
        set(row) == fields and code(row["record_id"]) and type(row["complete"]) is bool,
        "Unexpected packet fields",
    )
    info = dict(task=task, record_id=row["record_id"], complete=row["complete"])
    if task == "B":
        require(
            re.fullmatch("[a-f0-9]{64}", row["lock_sha256"])
            and row["request_locator"].strip(),
            "B needs a signed-off human file digest and request locator",
        )
        info["request_locator"] = row["request_locator"]
    content = [{"type": "input_text", "text": json.dumps(info)}]
    seen, hashes, kinds = set(), {}, set()
    for item in row["documents"]:
        require(
            set(item) == {"id", "kind", "path", "render", "permitted"}
            and item["permitted"] is True,
            "Confirm file rights and fields",
        )
        doc, kind = item["id"], item["kind"]
        require(
            code(doc)
            and doc not in seen
            and kind in (A_KINDS if task == "A" else KINDS),
            "Invalid or duplicate source for this task",
        )
        seen.add(doc)
        kinds.add(kind)
        path = (root / item["path"]).resolve()
        require(
            path.is_relative_to(root.resolve()) and path.is_file(),
            "Source outside packet",
        )
        hashes[doc] = digest(path.read_bytes())
        pages = read_pages(path, item["render"])
        require(pages, "No pages")
        for number, (txt, image) in enumerate(pages, 1):
            content.append(
                dict(
                    type="input_text",
                    text=json.dumps(
                        dict(source=doc, kind=kind, page=number, text=txt),
                        ensure_ascii=False,
                    ),
                )
            )
            if image:
                content.append(
                    dict(
                        type="input_image",
                        detail="high",
                        image_url="data:image/png;base64," + image,
                    )
                )
    if row["complete"]:
        require("exchange" in kinds or {"review", "reply"} <= kinds, "Missing exchange")
        require(task == "A" or "article" in kinds, "Missing article")
    require(seen, "No evidence")
    prompt = (
        SHARED
        + "\n"
        + TASKS[task]
        + (
            "\nUse the supplied record_id. Return an empty matches list for negative or abstain. "
            "With incomplete evidence, do not treat an unsuccessful search as evidence of absence. "
            "A requires blank published_claim, published_locator and search_record. "
            "B requires a complete file to flag. Use the exact neutral request_locator for B."
        )
    )
    body = dict(
        model=MODEL,
        reasoning={"effort": "medium"},
        store=False,
        instructions=prompt,
        input=[{"role": "user", "content": content}],
        text={
            "format": {
                "type": "json_schema",
                "name": "study_check",
                "strict": True,
                "schema": SCHEMA,
            }
        },
    )
    entry = dict(
        custom_id=task + "-" + row["record_id"],
        method="POST",
        url="/v1/responses",
        body=body,
    )
    log = dict(
        info,
        hashes=hashes,
        model=MODEL,
        prompt_sha256=digest(prompt.encode()),
        schema_sha256=digest(json.dumps(SCHEMA, sort_keys=True).encode()),
        request_sha256=digest(json.dumps(entry, sort_keys=True).encode()),
    )
    if task == "B":
        log["lock_sha256"] = row["lock_sha256"]
    return entry, log


def validate(data, manifest):
    schema_check(data, SCHEMA)
    task = manifest["task"]
    require(
        data["record_id"] == manifest["record_id"] and data["task"] == task,
        "Mismatched response",
    )
    require(data["reason"].strip(), "Provide a reason")
    found = data["matches"]
    if data["decision"] != "flag":
        require(not found, "Unexpected matches")
        require(
            not (
                task == "A"
                and data["decision"] == "negative"
                and not manifest["complete"]
            ),
            "Incomplete screen",
        )
    else:
        require(
            found and (task == "A" or (len(found) == 1 and manifest["complete"])),
            "Insufficient evidence",
        )
        for m in found:
            require(
                all(
                    m[k].strip()
                    for k in [
                        "request_id",
                        "request_locator",
                        "original_claim_ref",
                        "completion_or_result",
                        "reply_locator",
                    ]
                ),
                "Missing support",
            )
            placement = [
                m[k].strip()
                for k in ("published_claim", "published_locator", "search_record")
            ]
            if task == "A":
                require(not any(placement), "Placement in a neutral screen")
            else:
                require(
                    all(placement)
                    and m["request_locator"] == manifest["request_locator"],
                    "Incomplete cross-check",
                )
    return data


def reconcile(ledger, results):
    """Match by custom_id, independent of batch order. Preserve raw files and audit all failures."""
    seen = {}
    for row in results:
        ref = row["custom_id"]
        require(
            ref in ledger and ref not in seen, "Unrecognized or repeated response ID"
        )
        seen[ref] = row
    for ref, meta in ledger.items():
        item = seen.get(ref)
        usage = {}
        try:
            require(
                item
                and not item.get("error")
                and item["response"]["status_code"] == 200,
                "Missing or failed response",
            )
            body = item["response"]["body"]
            usage = body.get("usage") or {}
            require(
                body["status"] == "completed" and body["model"] == meta["model"],
                "Incomplete output or model drift",
            )
            parts = [
                p
                for x in body["output"]
                if x["type"] == "message"
                for p in x["content"]
            ]
            require(
                len(parts) == 1 and parts[0]["type"] == "output_text",
                "Refusal or ambiguous answer",
            )
            checked = validate(json.loads(parts[0]["text"]), meta)
            failure = False
        except (ValueError, KeyError, TypeError, AttributeError):
            checked = dict(
                task=meta["task"],
                record_id=meta["record_id"],
                decision="abstain",
                reason="Unusable or missing response. Review the private log.",
                matches=[],
            )
            failure = True
        yield dict(
            custom_id=ref,
            prediction=checked,
            validation_failure=failure,
            usage=usage,
            raw_sha256=digest(json.dumps(item, sort_keys=True).encode())
            if item
            else None,
        )


def build(path, task, dest):
    require(task in TASKS, "Unknown task")
    path = path.resolve()
    require(
        not path.is_relative_to(ROOT) and not dest.resolve().is_relative_to(ROOT),
        "Keep source and output outside the public repository",
    )
    dest.mkdir(mode=0o700, parents=True, exist_ok=False)
    ledger = {}
    tmp = dest / "incomplete.tmp"
    with tmp.open("xb") as f:
        for record in json.loads(path.read_text(encoding="utf-8")):
            req, meta = prepare(record, path.parent, task)
            key = req["custom_id"]
            require(key not in ledger, "Duplicate record")
            ledger[key] = meta
            f.write(json.dumps(req).encode() + b"\n")
            require(
                f.tell() < 190000000 and len(ledger) <= 50000,
                "Split batch into smaller private manifests",
            )
    require(ledger, "Empty batch")
    (dest / "ledger.json").write_text(json.dumps(ledger, indent=2))
    tmp.rename(dest / "requests.jsonl")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="mode", required=True)
    prep = subs.add_parser("prepare")
    prep.add_argument("task", choices=["A", "B"])
    prep.add_argument("manifest", type=Path)
    prep.add_argument("out", type=Path)
    review = subs.add_parser("check")
    review.add_argument("folder", type=Path)
    review.add_argument("returned", type=Path, nargs="+")
    a = parser.parse_args()
    if a.mode == "prepare":
        build(a.manifest, a.task, a.out)
    else:
        require(
            not a.folder.resolve().is_relative_to(ROOT), "Private directory required"
        )
        ledger = json.loads((a.folder / "ledger.json").read_text())
        returned = [
            json.loads(line)
            for path in a.returned
            for line in path.read_text().splitlines()
            if line
        ]
        out = list(reconcile(ledger, returned))
        with (a.folder / "checked.jsonl").open("x") as f:
            for item in out:
                print(json.dumps(item), file=f)
        if any(r["validation_failure"] for r in out):
            raise SystemExit(
                "Hold results for transport, validation and model-version review."
            )
