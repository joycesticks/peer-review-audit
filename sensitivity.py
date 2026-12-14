"""Study-specific sensitivity calculations for invented records. No external I/O."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product

from main_analysis import run

W, S = "weakens", "supports"
R, D, U = "response_only", "disclosed", "unresolved"
TYPES = ("new_experiment", "reanalysis")
COLUMNS = ((W, R), (W, D), (S, R), (S, D))


@dataclass(frozen=True)
class History:
    paper: str
    version: str
    complete_mandatory: bool


@dataclass(frozen=True)
class Check:
    """One completed, reconciled candidate. Retain unresolved judgments explicitly."""

    paper: str
    key: str
    direction: str
    placement: str
    qualification: str
    kind: str
    anchor: str
    round_number: int
    in_reply: bool
    unmasking: bool
    redaction: bool
    first_pass: bool


def validate(roster, checks):
    ids = {h.paper for h in roster}
    if not ids or len(ids) != len(roster):
        raise ValueError("Missing or duplicated roster")
    for h in roster:
        if not (
            type(h.paper) is str
            and h.paper.strip()
            and h.paper.strip() == h.paper
            and h.version in ("confirmed", "none", "uncertain")
            and type(h.complete_mandatory) is bool
        ):
            raise ValueError("Invalid paper metadata")
    seen = set()
    for c in checks:
        if (
            c.paper not in ids
            or not isinstance(c.key, str)
            or not c.key.strip()
            or c.key.strip() != c.key
            or (c.paper, c.key) in seen
        ):
            raise ValueError("Unmatched or duplicate check")
        seen.add((c.paper, c.key))
        if not (
            c.kind in TYPES
            and c.anchor in ("original", "round1", "indirect")
            and c.direction in (W, S, "mixed", "unclear", "concealed")
            and c.placement in (R, D, U)
            and c.qualification in ("qualified", "unqualified", U)
            and type(c.round_number) is int
            and c.round_number >= 1
            and all(
                type(t) is bool
                for t in (c.in_reply, c.unmasking, c.redaction, c.first_pass)
            )
        ):
            raise ValueError("Missing or invalid check label")
        if c.placement == R and not c.in_reply:
            raise ValueError("A reply-only result requires reply evidence")
        if c.direction == "concealed" and (c.placement != U or c.in_reply):
            raise ValueError("A wholly concealed result cannot have known placement")


def cell(c, include_mixed=False):
    direction = W if include_mixed and c.direction == "mixed" else c.direction
    key = (direction, c.placement)
    return COLUMNS.index(key) if key in COLUMNS else None


def by_paper(roster, checks, include_mixed=False):
    rows = {h.paper: [0, 0, 0, 0] for h in roster}
    for c in checks:
        j = cell(c, include_mixed)
        if j is not None:
            rows[c.paper][j] += 1
    return list(rows.values())


def difference(counts):
    a, b, c, d = counts
    return F(a, a + b) - F(c, c + d) if a + b and c + d else None


def points(x):
    return None if x is None else float(100 * x)


def average(values):
    return sum(values, F()) / len(values) if values else None


def describe(rows):
    totals = list(map(sum, zip(*rows)))
    weak = [F(a, a + b) for a, b, c, d in rows if a + b]
    support = [F(c, c + d) for a, b, c, d in rows if c + d]
    paired = [d for row in rows if (d := difference(row)) is not None]
    equal = average(weak) - average(support) if weak and support else None
    return dict(
        cells=totals,
        weakening_pct=points(F(totals[0], sum(totals[:2]))) if weak else None,
        supporting_pct=points(F(totals[2], sum(totals[2:]))) if support else None,
        pooled_pp=points(difference(totals)),
        paired_pp=points(average(paired)),
        paired_papers=len(paired),
        equal_paper_pp=points(equal),
        classified_per_paper=dict(sorted(Counter(map(sum, rows)).items())),
    )


def stratified(type_totals):
    mass = weighted = F()
    omitted = []
    for name, counts in type_totals.items():
        w, s = sum(counts[:2]), sum(counts[2:])
        if not w or not s:
            omitted.append(name)
            continue
        weight = F(w * s, w + s)
        mass += weight
        weighted += weight * difference(counts)
    return dict(mh_pp=points(weighted / mass) if mass else None, omitted=omitted)


def secondary(checks):
    weakening = [c for c in checks if c.direction == W]
    placed = [c for c in weakening if c.placement != U]
    known = [c for c in placed if c.qualification != U]
    adverse = sum(c.placement == R and c.qualification == "unqualified" for c in known)
    uncertain = sum(c.placement == R and c.qualification == U for c in placed)
    return dict(
        numerator=adverse,
        denominator=len(known),
        weakening=len(weakening),
        unknown_placement=len(weakening) - len(placed),
        unknown_qualification_with_known_placement=len(placed) - len(known),
        unknown_either=len(weakening) - len(known),
        percent=100 * adverse / len(known) if known else None,
        qualification_scenarios_pct=[
            100 * adverse / len(placed),
            100 * (adverse + uncertain) / len(placed),
        ]
        if placed
        else None,
    )


def options(c):
    """Unclear or wholly hidden direction may be outside the binary contrast."""
    if c.direction == "mixed":
        return (None,)
    labels = (W, S) if c.direction not in (W, S) else (c.direction,)
    places = (R, D) if c.placement == U else (c.placement,)
    choices = tuple(COLUMNS.index(x) for x in product(labels, places))
    # An unresolved, not-yet-located reply may be hidden by a redaction.
    return choices + (None,) if len(labels) > 1 else choices


def bounds(checks, redactions_only=False, *, max_states=500000):
    """Exact attainable pooled tables. No imputation and no truncation of bounds."""
    base = [0] * 4
    missing = []
    for c in checks:
        k = cell(c)
        if k is not None:
            base[k] += 1
        elif c.direction != "mixed" and (not redactions_only or c.redaction):
            missing.append(options(c))
    states = {tuple(base)}
    for choices in missing:
        next_states = set()
        for t in states:
            for j in choices:
                u = list(t)
                if j is not None:
                    u[j] += 1
                next_states.add(tuple(u))
                if len(next_states) > max_states:
                    raise OverflowError(
                        "Hold. Too many attainable tables for exact enumeration."
                    )
        states = next_states
    lowest = highest = None
    defined = 0
    for t in states:
        d = difference(t)
        if d is not None:
            defined += 1
            lowest = d if lowest is None else min(lowest, d)
            highest = d if highest is None else max(highest, d)
    return dict(
        unresolved=len(missing),
        tables=len(states),
        defined=defined,
        lower_pp=points(lowest),
        upper_pp=points(highest),
    )


def sensitivity(roster, checks):
    validate(roster, checks)
    original = [c for c in checks if c.first_pass]
    first = [c for c in original if c.anchor != "indirect"]
    meta = {h.paper: h for h in roster}

    def subset(which):
        return describe(by_paper(roster, [c for c in first if which(c)]))

    alternatives = {k: subset(lambda c: c.kind == k) for k in TYPES}
    mh = stratified({k: stats["cells"] for k, stats in alternatives.items()})
    alternatives.update(
        {
            v: subset(lambda c: meta[c.paper].version == v)
            for v in ("confirmed", "none", "uncertain")
        }
    )
    alternatives.update(
        direct_original=subset(lambda c: c.anchor == "original"),
        including_indirect=describe(by_paper(roster, original)),
        complete_mandatory=subset(lambda c: meta[c.paper].complete_mandatory),
        mixed_as_weakening=describe(by_paper(roster, first, True)),
        reply_contained=subset(lambda c: c.in_reply),
        masking_intact=subset(lambda c: not c.unmasking),
        first_round=subset(lambda c: c.round_number == 1),
        later_round=subset(lambda c: c.round_number > 1),
    )
    rows = by_paper(roster, first)
    paired = {
        h.paper for h, t in zip(roster, rows, strict=True) if difference(t) is not None
    }
    return dict(
        primary=describe(rows),
        paired_characteristics=dict(
            versions=dict(Counter(meta[k].version for k in paired)),
            complete_mandatory=sum(meta[k].complete_mandatory for k in paired),
            classified_checks_by_type=dict(
                Counter(
                    c.kind for c in first if c.paper in paired and cell(c) is not None
                )
            ),
        ),
        secondary=secondary(first),
        redaction_bounds=bounds(first, True),
        all_missing_bounds=bounds(first),
        by_type_adjusted=mh,
        alternatives=alternatives,
    )


def analyze(roster, checks, *, confirmation_allowed=False):
    """Keep repeat-only discoveries separate. Numerical checks must pass before return."""
    extras = sensitivity(roster, checks)
    rows = by_paper(
        roster, [c for c in checks if c.first_pass and c.anchor != "indirect"]
    )
    result = run(rows, confirmation_allowed=confirmation_allowed)
    main = extras["primary"]
    for kind in ("pooled", "paired"):
        if result[kind]["difference_pp"] != main[kind + "_pp"]:
            x, y = result[kind]["difference_pp"], main[kind + "_pp"]
            if x is None or y is None or abs(x - y) > 0.000001:
                raise ValueError("Hold. Sensitivity and primary estimates disagree.")
    if (
        result["counts"]["cells"] != main["cells"]
        or result["counts"]["paired_papers"] != main["paired_papers"]
    ):
        raise ValueError("Hold. Paper and check counts disagree.")
    return dict(main=result, additional=extras)
