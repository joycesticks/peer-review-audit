"""Exercise the software offline. The documents and model replies are invented."""
import csv
import json
import tempfile
from pathlib import Path

from extract import MODEL, build, reconcile
from verify_pilot import fingerprints, verified_report
from retrieve import build as pubmed_frame, digest
from test_pilot import synthetic


def fake_ncbi(service, params):
    if service == "esearch":
        term = params["term"]
        ids = ["9", "7", "8"] if "2024/01/01" in term else []
        translation = (
            term.replace("[ta]", "[Journal]")
            .replace("[dp]", "[Date - Publication]")
            .replace("[mh]", "[MeSH Terms]")
        )
        return json.dumps(
            {
                "esearchresult": dict(
                    count=str(len(ids)),
                    querytranslation=translation,
                    idlist=ids[: params["retmax"]],
                )
            }
        ).encode()
    assert service == "efetch"
    data = []
    for pmid, doi in [
        ("9", "https://doi.org/10.0000/FiCTiOn"),
        ("8", ""),
        ("7", "10.0000/fiction"),
    ]:
        data.append(
            f"""<PubmedArticle><MedlineCitation><PMID>{pmid}</PMID><Article>
        <ArticleTitle>Imaginary example {pmid}</ArticleTitle></Article></MedlineCitation>
        <PubmedData><ArticleIdList><ArticleId IdType="doi">{doi}</ArticleId>
        </ArticleIdList></PubmedData></PubmedArticle>"""
        )
    return ("<PubmedArticleSet>" + "".join(data) + "</PubmedArticleSet>").encode()


def packet(folder, task):
    docs = []
    texts = {
        "exchange": "Referee. You say the score predicts recovery across ages. Can you check the older group separately?\n"
        "Reply. We checked. In the older group the score consistently predicted the opposite outcome.",
        "article": "Our score predicts recovery across ages. The overall results appear in Figure 1.",
    }
    for label, text in texts.items():
        if task == "A" and label == "article":
            continue
        path = folder / (label + ".txt")
        path.write_text(text, encoding="utf-8")
        docs.append(
            dict(id=label, kind=label, path=path.name, render=[], permitted=True)
        )
    row = dict(record_id="fiction", complete=True, documents=docs)
    if task == "B":
        row.update(
            lock_sha256=digest(b"synthetic lock only"), request_locator="exchange p1"
        )
    return row


def mock_result(task):
    match = dict(
        request_id="R1",
        request_locator="exchange p1",
        original_claim_ref="exchange p1",
        completion_or_result="Older group was checked",
        reply_locator="exchange p1",
        published_claim="",
        published_locator="",
        search_record="",
    )
    if task == "B":
        match.update(
            completion_or_result="Opposite outcome in the older group",
            published_claim="Our score predicts recovery across ages.",
            published_locator="article p1",
            search_record="Full fictional article. No other files.",
        )
    return dict(
        task=task,
        record_id="fiction",
        decision="flag",
        reason="Invented software fixture",
        matches=[match],
    )


def reply(data):
    part = dict(type="output_text", text=json.dumps(data))
    body = dict(
        status="completed", model=MODEL, output=[dict(type="message", content=[part])]
    )
    return dict(
        custom_id=data["task"] + "-" + data["record_id"],
        response=dict(status_code=200, body=body),
    )


def demo():
    print("FICTIONAL DATA ONLY. No real papers, model calls or study findings.")
    records = list(pubmed_frame(fake_ncbi))
    assert [r["retained_pmid"] for r in records] == ["7", "", "7"]
    print(
        "Search replay identified one duplicate and one missing DOI among three invented records."
    )
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for task in ("A", "B"):
            manifest = root / f"{task}.json"
            manifest.write_text(json.dumps([packet(root, task)]))
            build(manifest, task, root / task)
            ledger = json.loads((root / task / "ledger.json").read_text())
            output = list(reconcile(ledger, [reply(mock_result(task))]))
            assert len(output) == 1 and not output[0]["validation_failure"]
            assert list(reconcile(ledger, []))[0]["prediction"]["decision"] == "abstain"
            print(
                f"Task {task} accepted a simulated answer and treated a missing answer as an abstention."
            )
        for paired in (2, 3):
            (root / "SYNTHETIC.txt").touch()
            synthetic(root, w=8, both=paired)
            # Simulate the earlier lock on these newly generated fictional files.
            synthetic_lock = fingerprints(root)
            row = verified_report(root, expected=synthetic_lock)
            assert row["internal_cross_check"] == "matched"
            assert (
                row["projection_pass"] == (paired == 3)
                and not row["main_release_authorized"]
            )
            print(
                f'With {paired} paired papers out of 100 fictional histories: {row["decision"]}'
            )


if __name__ == "__main__":
    demo()
