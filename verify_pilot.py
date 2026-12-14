"""Internal numerical cross-check. No network access, paper identifiers or joint outcome table in the report."""
import argparse
import csv
import json
import re
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

import pilot

FILES = ("pilot_roster.csv", "locked_checks.csv")
LIMIT = Fraction(7, 10)
DECISIONS = (
    "Stop and report low yield. Do not top up.",
    "Stop. Retrain and register a fresh pilot before retrying.",
    "Estimation only or stop. No confirmatory conclusion.",
    "Eligible to consider confirmation, subject to resources and a linked main registration.",
)


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            if any(row.values()):
                yield {k: v.strip() for k, v in row.items()}


def agreement(matrix, levels, rare=None):
    """Reconstruct AC1 from the two-reader frequency table using integer totals."""
    n = sum(matrix.values())
    diagonal = sum(v for (left, right), v in matrix.items() if left == right)
    margins = Counter()
    for (left, right), v in matrix.items():
        margins[left] += v
        margins[right] += v
    # Multiply both terms of (observed - chance)/(1 - chance) by (2n)^2 (K-1).
    base = 4 * n * n * (levels - 1)
    chance = 4 * n * n - sum(c * c for c in margins.values())
    ac = (
        Fraction(4 * n * diagonal * (levels - 1) - chance, base - chance) if n else None
    )
    passed = n >= 30 and ac >= LIMIT
    result = dict(
        n=n, agreement=diagonal / n if n else None, ac1=float(ac) if n else None
    )
    if rare:
        both = matrix[rare, rare]
        either = margins[rare] - both
        pa = Fraction(2 * both, margins[rare]) if either else None
        result.update(
            label=rare,
            either_reader=either,
            positive_agreement=float(pa) if either else None,
            review_all_rare_calls=either < 10,
        )
        passed = passed and (either < 10 or pa >= LIMIT)
    return dict(result, passed=passed)


def recalculate(folder):
    """Use rank parity, sets and paper counts. The original routine validates the input."""
    roster = list(rows(folder / FILES[0]))
    primary = {
        (r["paper_id"], "a" if int(r["pilot_rank"]) % 2 else "b") for r in roster
    }
    sets = {"a": set(), "b": set()}
    tally = {"weakens": Counter(), "supports": Counter()}
    scales = {
        "central": (3, None),
        "direction": (4, "weakens"),
        "placement": (3, "response_only"),
    }
    matrices = {name: Counter() for name in scales}
    for check in rows(folder / FILES[1]):
        paper = check["paper_id"]
        key = paper, check["check_id"]
        for reader in sets:
            if check["found_" + reader] == "1":
                sets[reader].add(key)
        for name in scales:
            pair = check[name + "_1"], check[name + "_2"]
            if pair != ("", "") and pair != ("concealed", "concealed"):
                matrices[name][pair] += 1
        direction = check["direction_final"]
        if (
            check["central_final"] == "primary"
            and direction in tally
            and check["placement_final"] != "unresolved"
            and any(
                (paper, reader) in primary and key in s for reader, s in sets.items()
            )
        ):
            tally[direction][paper] += 1

    a, b = sets.values()
    detections = len(a) + len(b)
    detection = 1 - Fraction(len(a ^ b), detections) if detections else None
    scores = {k: agreement(matrices[k], *v) for k, v in scales.items()}
    reliable = (
        detection is not None
        and detection >= LIMIT
        and all(s["passed"] for s in scores.values())
    )
    counts = {k: sum(v.values()) for k, v in tally.items()}
    distinct = {k: len(v) for k, v in tally.items()}
    paired = len(tally["weakens"].keys() & tally["supports"].keys())
    enough = min(distinct.values()) >= 5
    projection = min(counts.values()) * 1250 >= 100 * 100 and paired * 1250 >= 30 * 100
    status = next(
        i for i, ok in enumerate((enough, reliable, projection, False)) if not ok
    )
    return dict(
        histories=len(roster),
        detection_agreement=float(detection) if detections else None,
        agreement=scores,
        first_pass_known_checks=counts,
        distinct_papers=distinct,
        paired_papers=paired,
        yield_pass=enough,
        agreement_pass=reliable,
        projection_pass=projection,
        decision=DECISIONS[status],
        main_release_authorized=False,
    )


def fingerprints(folder):
    return {name: sha256((folder / name).read_bytes()).hexdigest() for name in FILES}


def load_lock(path):
    """The custodian supplies the original separately preserved checksum record."""
    def unique_pairs(pairs):
        if len(pairs) != len(dict(pairs)):
            raise ValueError("Duplicate lock key")
        return dict(pairs)

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)


def verified_report(folder, *, expected):
    if (
        not isinstance(expected, dict)
        or expected.keys() != set(FILES)
        or any(
            not isinstance(v, str) or not re.fullmatch("[0-9a-f]{64}", v)
            for v in expected.values()
        )
    ):
        raise ValueError("Hold. Expected two original SHA-256 values.")
    hashes = fingerprints(folder)
    if hashes != expected:
        raise ValueError("Hold. Pilot input differs from the original lock.")
    original = pilot.report(folder)
    check = recalculate(folder)
    if hashes != fingerprints(folder) or original != check:
        raise ValueError(
            "Hold the decision. Input files changed or the calculations disagree."
        )
    return dict(
        check,
        source_hashes=hashes,
        internal_cross_check="matched",
        source="SYNTHETIC EXERCISE ONLY"
        if (folder / "SYNTHETIC.txt").exists()
        else "Private input. Verify provenance independently.",
    )


def decision_copy(report):
    """Allow-list the summary for the decision team. The complete report stays private."""
    summary = {key: report[key] for key in (
        "histories", "first_pass_known_checks", "distinct_papers", "paired_papers",
        "detection_agreement", "yield_pass", "agreement_pass", "projection_pass",
        "decision", "main_release_authorized", "internal_cross_check", "source",
    )}
    summary["agreement"] = {
        task: {key: report["agreement"][task][key] for key in (
            "n", "agreement", "ac1", "positive_agreement", "review_all_rare_calls",
            "passed",
        ) if key in report["agreement"][task]}
        for task in ("central", "direction", "placement")
    }
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--lock", type=Path, required=True,
                        help="Separately preserved JSON with the two original hashes")
    parser.add_argument("--decision-only", action="store_true",
                        help="Withhold the private file hashes and rare-call counts")
    args = parser.parse_args()
    try:
        summary = verified_report(args.folder, expected=load_lock(args.lock))
        if args.decision_only:
            summary = decision_copy(summary)
    except (
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        OSError,
        csv.Error,
        ArithmeticError,
    ):
        raise SystemExit(
            "HOLD. Reconcile the locked files and calculations privately. No decision issued."
        )
    print(json.dumps(summary, indent=2, sort_keys=True))
