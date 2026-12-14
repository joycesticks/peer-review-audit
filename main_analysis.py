"""Proposed main contrasts for offline rehearsal. No data retrieval or study authorization."""
from fractions import Fraction
from functools import reduce
from hashlib import sha256
from math import lcm, isfinite
from statistics import NormalDist

import numpy as np

from check_main import Reference

SEED, DRAWS, MIN_VALID, TARGET = 61001, 10000, 9500, 1250
NAMES = ("pooled", "paired")
NORMAL = NormalDist()
# Each row is one history in frozen order, even if it contains zero checks.
# Columns are weakening reply-only, weakening disclosed, supporting reply-only, supporting disclosed.


def validate(rows):
    if not len(rows):
        raise ValueError("Empty paper roster")
    for row in rows:
        if len(row) != 4 or any(type(n) is not int or n < 0 for n in row):
            raise ValueError(
                "Expected four nonnegative integer cell counts per history"
            )
    maximum = len(rows) * max(map(sum, rows))
    if 2 * maximum**2 > np.iinfo(np.int64).max:
        raise OverflowError("Counts exceed safe cross-product range")


def table(rows):
    """Additive columns give both statistics, including repeated sampled papers."""
    validate(rows)
    # A rational contrast for each paired history. Use a common denominator so
    # ties in the bootstrap do not depend on the order of floating-point sums.
    contrasts = [
        Fraction(a, a + b) - Fraction(c, c + d) if a + b and c + d else None
        for a, b, c, d in rows
    ]
    scale = reduce(lcm, (x.denominator for x in contrasts if x is not None), 1)
    dtype = np.int64 if scale * len(rows) <= np.iinfo(np.int64).max else object
    grid = np.array(
        [
            (
                a,
                a + b,
                c,
                c + d,
                int(x * scale) if x is not None else 0,
                int(x is not None),
            )
            for (a, b, c, d), x in zip(rows, contrasts)
        ],
        dtype=dtype,
    )
    return grid, scale


def statistics(sums, scale):
    a, w, c, s, g, k = sums.T
    out = np.full((len(sums), 2), np.nan)
    ok = (w > 0) & (s > 0)
    out[ok, 0] = (a[ok] * s[ok] - c[ok] * w[ok]) / (w[ok] * s[ok])
    paired = k > 0
    out[paired, 1] = g[paired] / (k[paired] * scale)
    return out


def groups(rows):
    w = [a + b for a, b, c, d in rows]
    s = [c + d for a, b, c, d in rows]
    pair = [r for r, i, j in zip(rows, w, s) if i and j]

    def totals(subset):
        return [sum(r[i] for r in subset) for i in range(4)]

    return dict(
        histories=len(rows),
        cells=totals(rows),
        paired_cells=totals(pair),
        checks=[sum(w), sum(s)],
        papers=[sum(map(bool, w)), sum(map(bool, s))],
        paired_papers=len(pair),
        zero_classifiable=sum(not (a + b) for a, b in zip(w, s)),
    )


def adjusted_probs(point, valid, jack):
    """Midrank bias correction and leave-one-history-out acceleration."""
    p = (
        np.count_nonzero(valid < point) + 0.5 * np.count_nonzero(valid == point)
    ) / len(valid)
    if not 0 < p < 1:
        return None
    z = NORMAL.inv_cdf(float(p))
    influence = jack.mean() - jack
    norm = np.linalg.norm(influence)
    if norm == 0 or np.ptp(jack) == 0:
        return None
    acc = np.sum((influence / norm) ** 3) / 6
    probs = []
    for tail in (0.025, 0.975):
        t = z + NORMAL.inv_cdf(tail)
        denom = 1 - acc * t
        if not isfinite(denom) or denom <= 0:
            return None
        probs.append(NORMAL.cdf(z + t / denom))
    return probs if probs[0] < probs[1] else None


def interval(point, boot, jack, counts, kind):
    """All internal estimates are proportions. Report differences in percentage points."""
    valid = boot[np.isfinite(boot)]
    reasons = []
    if counts["histories"] != TARGET:
        reasons.append("roster_size")
    if kind == "pooled":
        if min(counts["checks"]) < 30 or min(counts["papers"]) < 20:
            reasons.append("pooled_minimum")
    elif counts["paired_papers"] < 20:
        reasons.append("paired_minimum")
    x = counts["cells" if kind == "pooled" else "paired_cells"]
    if min(x) == 0:
        reasons.append("constant_or_absent_direction")
    if not isfinite(point):
        reasons.append("undefined")
    if len(valid) < MIN_VALID:
        reasons.append("draw_failures")
    if not len(valid) or np.ptp(valid) == 0:
        reasons.append("constant_bootstrap")
    if not np.all(np.isfinite(jack)):
        reasons.append("undefined_jackknife")
    limits = None
    if not reasons:
        probs = adjusted_probs(point, valid, jack)
        if probs is None:
            reasons.append("bca_undefined")
        else:
            lo, hi = np.quantile(valid, probs, method="linear") * 100
            if not (isfinite(lo) and isfinite(hi) and lo < hi):
                reasons.append("degenerate_interval")
            else:
                limits = [float(lo), float(hi)]
    return dict(
        difference_pp=100 * float(point) if isfinite(point) else None,
        valid=len(valid),
        failed=len(boot) - len(valid),
        bca95_pp=limits,
        upper_below_10=limits[1] < 10 if limits else None,
        withheld=reasons,
    )


def interpretation(left, right, *, confirmation_allowed):
    if left is None or right is None:
        return dict(pattern="report separately", both_inside_band=None)
    small = all(-10 < lo and hi < 10 for lo, hi in (left, right))
    if not confirmation_allowed:
        rule = "estimation only"
    elif min(left[0], right[0]) > 0:
        rule = "both above zero"
    elif max(left[1], right[1]) < 0:
        rule = "both below zero"
    else:
        rule = "report separately"
    return dict(pattern=rule, both_inside_band=small)


def draws(n):
    # Fix the integer format and order so both programs consume identical clusters.
    gen = np.random.Generator(np.random.PCG64(SEED))
    for start in range(0, DRAWS, 128):
        yield gen.integers(0, n, size=(min(128, DRAWS - start), n), dtype=np.int64)


def run(rows, *, confirmation_allowed=False):
    """No fitting or selection. The boolean only exercises a hypothetical decision rule."""
    if type(confirmation_allowed) is not bool:
        raise ValueError("Expected a boolean for the simulated decision rule")
    grid, scale = table(rows)
    counts = groups(rows)
    total = grid.sum(axis=0)
    point = statistics(total[None, :], scale)[0]
    jack = statistics(total - grid, scale)
    batches = []
    signature = sha256()
    ref = Reference(rows)
    ref.compare_fixed(counts, point, jack)
    for ids in draws(len(rows)):
        signature.update(ids.astype("<i8", copy=False).tobytes())
        values = statistics(grid[ids].sum(axis=1), scale)
        ref.compare_draws(ids, values)
        batches.append(values)
    boot = np.concatenate(batches)
    results = {
        kind: interval(point[i], boot[:, i], jack[:, i], counts, kind)
        for i, kind in enumerate(NAMES)
    }
    rule = interpretation(
        *(results[k]["bca95_pp"] for k in NAMES),
        confirmation_allowed=confirmation_allowed
    )
    ref.check_report(results, rule, confirmation_allowed)
    return dict(
        counts=counts,
        **results,
        rule=rule,
        draw_index_sha256=signature.hexdigest(),
        cross_check="matched",
        seed=SEED,
        draws=DRAWS,
        main_release_authorized=False
    )
