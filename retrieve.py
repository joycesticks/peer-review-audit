"""Build a private PubMed frame after registration. Importing this module is offline."""
import argparse
import calendar
import csv
import datetime as dt
import hashlib
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

QUERY = '"Nat Commun"[ta] AND {start}:{end}[dp] AND ("Humans"[mh] OR "Mice"[mh])'
START, END = "2024/01/01", "2025/12/31"
FULL = QUERY.format(start=START, end=END)
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
FIELDS = [
    "pmid",
    "doi",
    "title",
    "types",
    "pmcid",
    "possible_exclusion",
    "retained_pmid",
]
UTC = dt.timezone.utc


def require(cond, message):
    if not cond:
        raise ValueError(message)


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


def normalize(s):
    return re.sub(
        r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", s.strip().lower()
    ).strip()


def check_registration(registered_at, url, now):
    when = dt.datetime.fromisoformat(registered_at)
    require(
        when.tzinfo and when.utcoffset() == dt.timedelta(0),
        "Use a UTC registration timestamp",
    )
    require(
        re.fullmatch(
            r"https://(?:www\.)?osf\.io/(?:registrations/)?[a-zA-Z0-9]+/?", url
        ),
        "An OSF registration link is required",
    )
    require(
        now.date() == when.date() + dt.timedelta(days=1),
        "Outside the registered export day. Document and resolve the timing change first.",
    )


def ncbi_client(folder, email):
    require(
        re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email), "NCBI contact email required"
    )
    number = 0

    def request(service, params):
        nonlocal number
        number += 1
        time.sleep(0.5)
        data = urllib.parse.urlencode(
            dict(params, db="pubmed", tool="peer_review_audit", email=email)
        )
        with urllib.request.urlopen(
            EUTILS + service + ".fcgi?" + data, timeout=90
        ) as response:
            raw = response.read()
        stem = folder / f"{number:04d}-{service}"
        stem.with_suffix(".raw").write_bytes(raw)
        # Do not put the operator contact into the manifest.
        stem.with_suffix(".json").write_text(
            json.dumps(
                dict(
                    params=params,
                    sha256=digest(raw),
                    retrieved=dt.datetime.now(UTC).isoformat(),
                ),
                indent=2,
            ),
            encoding="utf-8",
        )
        return raw

    return request


def search(request, start, end, limit=10000):
    query = QUERY.format(start=start, end=end)
    payload = json.loads(
        request("esearch", dict(term=query, retmode="json", retmax=limit))
    )
    result = payload["esearchresult"]
    require(
        not payload.get("error")
        and not result.get("errorlist")
        and not result.get("ERROR"),
        "PubMed rejected the query",
    )
    warnings = result.get("warninglist") or {}
    require(
        not any(warnings.get(k) for k in ("phrasesignored", "quotedphrasesnotfound")),
        "Search term ignored. Inspect the saved translation.",
    )
    t = result.get("querytranslation", "").lower()
    # Conservative stop if the translated query loses a field, term or date.
    require(
        all(
            x in t
            for x in [
                "nat commun",
                "humans",
                "mice",
                "journal",
                "mesh",
                "publication",
                start,
                end,
            ]
        ),
        "Check unexpected PubMed translation before continuing",
    )
    n = int(result["count"])
    ids = result.get("idlist", [])
    require(
        n >= 0
        and len(set(ids)) == len(ids) == min(n, limit)
        and all(re.fullmatch("[1-9][0-9]*", x) for x in ids),
        "Incomplete or invalid PMID list",
    )
    return n, set(ids)


def collect_ids(request):
    total, _ = search(request, START, END, 0)
    require(total > 0, "Empty frame")
    out = set()
    for year in (2024, 2025):
        for month in range(1, 13):
            base = f"{year}/{month:02d}/"
            end = calendar.monthrange(year, month)[1]
            count, group = search(request, base + "01", base + str(end))
            if count > 10000:
                group = set()
                for day in range(1, end + 1):
                    date = base + f"{day:02d}"
                    n, subset = search(request, date, date)
                    require(n <= 10000, "One day exceeds ESearch limit")
                    group.update(subset)
                require(len(group) == count, "Monthly reconciliation failed")
            out.update(group)
    require(
        total == len(out) == search(request, START, END, 0)[0],
        "Full count changed or union disagrees",
    )
    return sorted(out, key=int)


def parse_articles(raw):
    root = ET.fromstring(raw)
    require(
        root.tag == "PubmedArticleSet" and root.find(".//ERROR") is None,
        "Bad EFetch response",
    )
    for node in root:
        require(node.tag == "PubmedArticle", "Unexpected PubMed record type")
        citation = node.find("MedlineCitation")
        article = citation.find("Article")
        identifiers = {
            item.get("IdType"): item.text or ""
            for item in node.findall("PubmedData/ArticleIdList/ArticleId")
        }
        doi = normalize(
            identifiers.get("doi", "")
            or article.findtext("ELocationID[@EIdType='doi']", "")
        )
        title = " ".join("".join(article.find("ArticleTitle").itertext()).split())
        types = sorted(
            {
                p.text
                for p in article.findall("PublicationTypeList/PublicationType")
                if p.text
            }
        )
        excluded = {
            "Retracted Publication",
            "Retraction of Publication",
            "Preprint",
            "Published Erratum",
            "Review",
            "Systematic Review",
            "Editorial",
            "Comment",
        }
        yield dict(
            pmid=citation.findtext("PMID"),
            doi=doi,
            title=title,
            types="|".join(types),
            pmcid=identifiers.get("pmc", ""),
            possible_exclusion="|".join(sorted(set(types) & excluded)),
            retained_pmid="",
        )


def build(request):
    ids = collect_ids(request)
    by_id = {}
    for offset in range(0, len(ids), 100):
        chunk = ids[offset : offset + 100]
        raw = request(
            "efetch", dict(id=",".join(chunk), retmode="xml", rettype="abstract")
        )
        rows = list(parse_articles(raw))
        require(
            len(rows) == len(chunk) and {x["pmid"] for x in rows} == set(chunk),
            "EFetch mismatch",
        )
        by_id.update((x["pmid"], x) for x in rows)
    earliest = {}
    for key in ids:
        row = by_id[key]
        if row["doi"]:
            row["retained_pmid"] = earliest.setdefault(row["doi"], key)
        else:
            row["possible_exclusion"] = "missing DOI"
        yield row


def order_key(doi, pmid, verified_output_hex, quality_control=False):
    """Custodian supplies a signature-verified pulse. This helper cannot authenticate a pulse."""
    require(
        re.fullmatch("[a-fA-F0-9]{128}", verified_output_hex),
        "Expected a 512-bit output value",
    )
    require(normalize(doi) and str(pmid).isdigit(), "Missing DOI or PMID")
    prefix = "PR3-QC" if quality_control else "PR3"
    return digest(
        f"{prefix}/{verified_output_hex.lower()}/{normalize(doi)}".encode()
    ), int(pmid)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--after-registration", action="store_true")
    p.add_argument("--registration-url", required=True)
    p.add_argument("--registration-utc", required=True)
    p.add_argument("--email", required=True)
    p.add_argument("--private-dir", type=Path, required=True)
    args = p.parse_args()
    require(args.after_registration, "No export before pilot registration")
    now = dt.datetime.now(UTC)
    check_registration(args.registration_utc, args.registration_url, now)
    dest = args.private_dir.resolve()
    require(
        not dest.is_relative_to(Path(__file__).resolve().parent),
        "Store data outside the source tree",
    )
    dest.mkdir(mode=0o700, parents=True, exist_ok=False)
    rows = list(build(ncbi_client(dest, args.email)))
    path = dest / "frame.csv"
    with path.open("x", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    manifest = dict(
        started=now.isoformat(),
        registration=args.registration_url,
        registered_utc=args.registration_utc,
        query=FULL,
        pmids=len(rows),
        sha256=digest(path.read_bytes()),
    )
    (dest / "frame.json").write_text(json.dumps(manifest, indent=2))
    print(
        "Private candidate export complete. Audit the translation and frame before publishing its hash."
    )
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
