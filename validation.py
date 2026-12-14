"""Proposed validation estimators. No model calls or access to pilot files."""
from collections import Counter
from fractions import Fraction as F

from sensitivity import W, S, R, D, U, cell, difference, points, validate

FLAG, NEG, ABSTAIN = "flag", "negative", "abstain"
POS = "positive"


def paper_weights(predictions, verified):
    """Validate the stratum sample sizes. The custodian verifies selection order separately."""
    if not predictions or not set(predictions.values()) <= {FLAG, NEG, ABSTAIN}:
        raise ValueError("Missing roster or unknown prediction")
    required = {key for key, x in predictions.items() if x != NEG}
    if not required <= set(verified) <= set(predictions):
        raise ValueError("Missing mandatory verification or unknown history")
    negatives = len(predictions) - len(required)
    sampled = (negatives + 4) // 5
    if len(verified) != len(required) + sampled:
        raise ValueError("Incorrect verification sample size")
    weights = {k: F(1) if k in required else F(negatives, sampled) for k in verified}
    # Compute from the achieved numbers separately. No weights for unsampled papers.
    n_neg = sum(x == NEG for x in predictions.values())
    m = sum(predictions[k] == NEG for k in verified)
    if (
        not n_neg <= 5 * m < n_neg + 5
        or sum(weights.values()) != len(predictions)
        or any(
            (w * m != n_neg if predictions[k] == NEG else w != 1)
            for k, w in weights.items()
        )
    ):
        raise ValueError("Hold. Sampling weights disagree.")
    return weights


def ratio(a, b):
    return dict(
        numerator=float(a), denominator=float(b), percent=points(F(a, b)) if b else None
    )


def performance(predictions, reference, weights):
    if not set(reference) == set(weights) <= set(predictions):
        raise ValueError("Prediction and reference records do not align")
    if (
        not set(predictions.values()) <= {FLAG, NEG, ABSTAIN}
        or not set(reference.values()) <= {POS, NEG, U}
        or any(v <= 0 for v in weights.values())
    ):
        raise ValueError("Invalid validation input")
    tally = Counter()
    raw = Counter()
    for key, y in reference.items():
        k = predictions[key], y
        raw[k] += 1
        tally[k] += weights[key]
    tp, fp, tn, fn, miss = [
        tally[k]
        for k in [(FLAG, POS), (FLAG, NEG), (NEG, NEG), (NEG, POS), (ABSTAIN, POS)]
    ]
    return dict(
        false_positive=ratio(fp, fp + tn),
        miss=ratio(fn, fn + tp),
        rejected_flags=ratio(fp, fp + tp),
        miss_with_abstentions=ratio(fn + miss, tp + fn + miss),
        abstentions=sum(predictions[k] == ABSTAIN for k in reference),
        unresolved=sum(y == U for y in reference.values()),
        raw_table={
            p: {y: raw[p, y] for y in (POS, NEG, U)} for p in (FLAG, NEG, ABSTAIN)
        },
    )


def verification(roster, checks, predictions, reference):
    """Task A and union-of-screens sensitivity. Never add these counts to the primary."""
    validate(roster, checks)
    if set(predictions) != {h.paper for h in roster}:
        raise ValueError("All paper predictions are required")
    weights = paper_weights(predictions, reference)
    cells = [F(0)] * 4
    added = Counter()
    by_group = {p: [0] * 4 for p in (FLAG, NEG, ABSTAIN)}
    positives = set()
    for c in checks:
        if c.paper not in weights:
            if not c.first_pass:
                raise ValueError("Repeat discovery outside the verification set")
            continue
        if c.anchor == "indirect":
            continue
        positives.add(c.paper)
        if not c.first_pass:
            added[c.direction, c.placement] += 1
        j = cell(c)
        if j is not None:
            cells[j] += weights[c.paper]
            by_group[predictions[c.paper]][j] += 1
    if positives != {k for k, v in reference.items() if v == POS}:
        raise ValueError("Eligible union and verified positive references disagree")
    # Independent expansion of the integer cells by stratum.
    L = sum(v == NEG for v in predictions.values())
    m = sum(predictions[k] == NEG for k in reference)
    for j in range(4):
        total = by_group[FLAG][j] + by_group[ABSTAIN][j]
        if cells[j] != total + (F(L * by_group[NEG][j], m) if m else 0):
            raise ValueError("Hold. Expanded verification counts disagree.")
    a, b, c, d = cells
    return dict(
        model=performance(predictions, reference, weights),
        negatives=L,
        sampled_negatives=m,
        negative_weight=float(F(L, m)) if m else None,
        weighted_cells=list(map(float, cells)),
        weakening=ratio(a, a + b),
        supporting=ratio(c, c + d),
        weighted_difference_pp=points(difference(cells)),
        new_checks=[
            dict(direction=x, placement=y, count=n)
            for (x, y), n in sorted(added.items())
        ],
    )


def task_b_reference(c):
    if c.direction == S or c.placement == D or c.qualification == "qualified":
        return NEG
    if c.direction == W and c.placement == R and c.qualification == "unqualified":
        return POS
    return U


def task_b(roster, checks, predictions):
    validate(roster, checks)
    ref = {
        (c.paper, c.key): task_b_reference(c)
        for c in checks
        if c.first_pass and c.anchor != "indirect"
    }
    if set(ref) != set(predictions):
        raise ValueError("Expected a prediction for each primary first-pass check")
    return performance(predictions, ref, {k: 1 for k in ref})
