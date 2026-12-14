"""Single calculation only. Use verify_pilot.py for the locked decision. No publication rates or contrast by direction."""
from fractions import Fraction as F
import argparse, csv, json
from pathlib import Path
from math import comb
from collections import Counter
from hashlib import sha256

from forms import HEADERS

tasks = {
    "central": ("primary", "indirect", "exclude"),
    "direction": ("weakens", "supports", "mixed", "unclear"),
    "placement": ("disclosed", "response_only", "unresolved"),
}
cutoff = F(7, 10)


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def score(rows, labels, rare=None):
    """Two raters per item. Fixed nominal label set, including zero-frequency levels."""
    pairs = [tuple(r) for r in rows]
    n = len(pairs)
    for r in pairs:
        check(len(r) == 2 and all(x in labels for x in r), "Invalid rating pair")
    counts = Counter(x for r in pairs for x in r)
    p = [F(counts[k], 2 * n) for k in labels] if n else []
    expected = sum(x * (1 - x) for x in p) / F(len(labels) - 1) if n else None
    observed = F(sum(a == b for a, b in pairs), n) if n else None
    ac = (observed - expected) / (1 - expected) if n and expected != 1 else None
    ok = n >= 30 and ac is not None and ac >= cutoff
    out = {
        "n": n,
        "agreement": float(observed) if n else None,
        "ac1": float(ac) if ac is not None else None,
    }
    if rare:
        either = sum(rare in r for r in pairs)
        pa = (
            F(2 * sum(a == b == rare for a, b in pairs), counts[rare])
            if counts[rare]
            else None
        )
        out.update(
            label=rare,
            either_reader=either,
            positive_agreement=float(pa) if pa is not None else None,
            review_all_rare_calls=either < 10,
        )
        if either >= 10:
            ok = ok and pa >= cutoff
    out["passed"] = ok
    return out


def read(folder, stem):
    with (folder / (stem + ".csv")).open(encoding="utf-8-sig", newline="") as h:
        rr = csv.DictReader(h)
        check(
            rr.fieldnames and sorted(rr.fieldnames) == sorted(HEADERS[stem].split(",")),
            "Bad header in " + stem,
        )
        records = []
        for row in rr:
            check(None not in row and None not in row.values(), "Bad CSV row width")
            if any(row.values()):
                records.append({k: v.strip() for k, v in row.items()})
        return records


def report(folder):
    roster = read(folder, "pilot_roster")
    cases = read(folder, "locked_checks")
    check(
        len(roster) == 100,
        "Requires exactly 100 pilot histories including zero-yield papers",
    )
    check(
        all(
            r["stage"] == "pilot"
            and r["both_screens_locked"] == "yes"
            and r["paper_id"]
            for r in roster
        ),
        "Wrong stage, missing ID or incomplete screens",
    )
    ids = {r["paper_id"] for r in roster}
    check(
        len(ids) == 100
        and {int(r["pilot_rank"]) for r in roster} == set(range(1, 101)),
        "Duplicate IDs or invalid pilot rank",
    )
    check(
        all(
            r["first_reader"] == ("A" if int(r["pilot_rank"]) % 2 else "B")
            for r in roster
        ),
        "First reader must alternate by rank",
    )
    first = {r["paper_id"]: r["first_reader"].lower() for r in roster}
    seen = set()
    joint = {k: [] for k in tasks}
    counts = Counter()
    papers = {"weakens": set(), "supports": set()}
    ndetected = overlap = 0
    for row in cases:
        paper, key = row["paper_id"], row["check_id"]
        check(
            paper in ids and key and (paper, key) not in seen,
            "Unknown paper or duplicate/empty check ID",
        )
        seen.add((paper, key))
        found = [row["found_" + role] for role in ("a", "b")]
        check(
            set(found) <= {"0", "1"} and "1" in found,
            "Each candidate must come from at least one independent search",
        )
        ndetected += found.count("1")
        overlap += int(found == ["1", "1"])
        for task, options in tasks.items():
            labels = [row[task + "_" + str(i)] for i in [1, 2]]
            final = row[task + "_final"]
            if task != "central" and row["central_final"] != "primary":
                check(
                    labels == ["", ""] and final == "",
                    "Enter indirect and excluded checks in secondary logs only",
                )
                continue
            if (
                task == "direction"
                and labels == ["concealed", "concealed"]
                and final == "concealed"
            ):
                continue
            check(
                all(x in options for x in labels + [final]),
                "Unresolved data entry in " + task + " for " + paper + " " + key,
            )
            if labels[0] != labels[1] or labels[0] != final:
                check(
                    row["adjudication_ref"],
                    "Retain an adjudication reference for each disagreement or override",
                )
            joint[task].append(labels)
        direction = row["direction_final"]
        if (
            row["found_" + first[paper]] == "1"
            and row["central_final"] == "primary"
            and row["placement_final"] in ("disclosed", "response_only")
            and direction in papers
        ):
            papers[direction].add(paper)
            counts[direction] += 1
    check(
        sum(int(r["a_total"]) + int(r["b_total"]) for r in roster) == ndetected,
        "Detection totals disagree",
    )
    for role in ("a", "b"):
        bypaper = Counter(r["paper_id"] for r in cases if r["found_" + role] == "1")
        check(
            all(int(r[role + "_total"]) == bypaper[r["paper_id"]] for r in roster),
            "Roster totals disagree with matched cases",
        )
    detection = F(2 * overlap, ndetected) if ndetected else None
    reliability = {
        task: score(
            joint[task],
            opts,
            {"direction": "weakens", "placement": "response_only"}.get(task),
        )
        for task, opts in tasks.items()
    }
    reliable = (
        detection is not None
        and detection >= cutoff
        and all(s["passed"] for s in reliability.values())
    )
    npaired = len(papers["weakens"] & papers["supports"])
    margin = {k: len(v) for k, v in papers.items()}
    yield_ok = min(margin.values()) >= 5
    target_ok = all(counts[k] >= 8 for k in papers) and npaired >= 3
    if not yield_ok:
        decision = "Stop and report low yield. Do not top up."
    elif not reliable:
        decision = "Stop. Retrain and register a fresh pilot before retrying."
    elif not target_ok:
        decision = "Estimation only or stop. No confirmatory conclusion."
    else:
        decision = "Eligible to consider confirmation, subject to resources and a linked main registration."
    return {
        "histories": len(ids),
        "detection_agreement": float(detection) if detection is not None else None,
        "agreement": reliability,
        "first_pass_known_checks": {k: counts[k] for k in papers},
        "distinct_papers": margin,
        "paired_papers": npaired,
        "yield_pass": yield_ok,
        "agreement_pass": reliable,
        "projection_pass": target_ok,
        "decision": decision,
        "main_release_authorized": False,
    }


def paired_pass(p):
    check(0 <= p <= 1, "Probability out of range")
    return 1 - sum(comb(100, i) * p**i * (1 - p) ** (100 - i) for i in range(3))


def digest(file):
    return sha256(file.read_bytes()).hexdigest()


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument(
        "folder", type=Path, help="Directory containing the two locked CSV inputs"
    )
    opts = a.parse_args()
    result = report(opts.folder)
    result["source_hashes"] = {
        n: digest(opts.folder / n) for n in ("pilot_roster.csv", "locked_checks.csv")
    }
    result["source"] = (
        "SYNTHETIC EXERCISE ONLY"
        if (opts.folder / "SYNTHETIC.txt").exists()
        else "Private input. Verify provenance independently."
    )
    print(json.dumps(result, indent=2))
