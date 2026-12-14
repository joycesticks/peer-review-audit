"""Second in-house calculation. Shares draw indices and definitions, not statistic code."""
from collections import Counter
from fractions import Fraction
from math import floor, fsum, isfinite
from statistics import NormalDist

TOLERANCE_PP = 0.000001


def require(ok):
    if not ok:
        raise ValueError("Hold. Main-study calculations disagree.")


def close(a, b):
    if a is None or b is None:
        return a is b
    return abs(a - b) <= TOLERANCE_PP


def alternative(counts):
    # A frequency table of four-cell paper types preserves repeated draws.
    wr = sr = w = s = paired = 0
    marginal = Fraction()
    for (i, j, k, l), m in counts.items():
        if not m:
            continue
        wr += i * m
        sr += k * m
        w += (i + j) * m
        s += (k + l) * m
        if i + j and k + l:
            paired += m
            marginal += m * (Fraction(i, i + j) - Fraction(k, k + l))
    return (
        float(Fraction(wr, w) - Fraction(sr, s)) if w and s else None,
        float(marginal / paired) if paired else None,
    )


def compare(other, actual):
    for first, second in zip(other, actual, strict=True):
        require(
            (first is None and second != second)
            or (first is not None and close(100 * first, 100 * second))
        )


def quantile(values, prob):
    x = prob * (len(values) - 1)
    k = floor(x)
    if k == len(values) - 1:
        return values[-1]
    return values[k] + (x - k) * (values[k + 1] - values[k])


def limits(value, distribution, leave_one, eligible):
    ordered = sorted(v for v in distribution if v is not None)
    if (
        not eligible
        or value is None
        or len(ordered) < 9500
        or ordered[0] == ordered[-1]
        or None in leave_one
        or len(set(leave_one)) == 1
    ):
        return None
    position = fsum((x < value) + (x == value) * 0.5 for x in ordered) / len(ordered)
    if position in (0, 1):
        return None
    normal = NormalDist()
    bias = normal.inv_cdf(position)
    mean = fsum(leave_one) / len(leave_one)
    second = fsum((mean - x) ** 2 for x in leave_one)
    if second == 0:
        return None
    acceleration = fsum((mean - x) ** 3 for x in leave_one) / (6 * second**1.5)
    answer = []
    critical = normal.inv_cdf(0.975)
    for z in (bias - critical, bias + critical):
        factor = 1 - z * acceleration
        if factor <= 0 or not isfinite(factor):
            return None
        answer.append(100 * quantile(ordered, normal.cdf(bias + z / factor)))
    return answer if answer[0] < answer[1] else None


class Reference:
    def __init__(self, rows):
        self.rows = list(map(tuple, rows))
        self.distributions = [[], []]

    def compare_fixed(self, counts, point, jack):
        w = {i for i, r in enumerate(self.rows) if any(r[:2])}
        s = {i for i, r in enumerate(self.rows) if any(r[2:])}
        pair = w & s
        cells = list(map(sum, zip(*self.rows)))
        paired = [sum(self.rows[i][j] for i in pair) for j in range(4)]
        sizes = [sum(cells[:2]), sum(cells[2:])]
        n = len(self.rows)
        require(
            counts
            == dict(
                histories=n,
                cells=cells,
                paired_cells=paired,
                checks=sizes,
                papers=[len(w), len(s)],
                paired_papers=len(pair),
                zero_classifiable=n - len(w | s),
            )
        )
        self.eligible = [
            n == 1250
            and all(cells)
            and min(sizes) >= 30
            and len(w) >= 20
            and len(s) >= 20,
            n == 1250 and all(paired) and len(pair) >= 20,
        ]
        counter = Counter(self.rows)
        self.point = alternative(counter)
        compare(self.point, point)
        self.jack = [[], []]
        for row, val in zip(self.rows, jack, strict=True):
            counter[row] -= 1
            x = alternative(counter)
            counter[row] += 1
            compare(x, val)
            for j in (0, 1):
                self.jack[j].append(x[j])

    def compare_draws(self, indices, computed):
        for draw, result in zip(indices.tolist(), computed, strict=True):
            freq = Counter(map(self.rows.__getitem__, draw))
            answer = alternative(freq)
            compare(answer, result)
            for j in (0, 1):
                self.distributions[j].append(answer[j])

    def check_report(self, results, rule, allow):
        intervals = []
        for j, kind in enumerate(("pooled", "paired")):
            r = results[kind]
            sample = self.distributions[j]
            failed = sample.count(None)
            require(
                len(sample) == 10000
                and failed == r["failed"]
                and r["valid"] == 10000 - failed
            )
            ci = limits(self.point[j], sample, self.jack[j], self.eligible[j])
            measured = r["bca95_pp"]
            require((ci is None) == (measured is None))
            require(bool(r["withheld"]) == (ci is None))
            if ci is not None:
                require(all(close(a, b) for a, b in zip(ci, measured, strict=True)))
            require(r["upper_below_10"] == (None if ci is None else ci[1] < 10))
            intervals.append(ci)
        expected = "report separately"
        narrow = None
        if None not in intervals:
            endpoints = sum(intervals, [])
            narrow = max(map(abs, endpoints)) < 10
            if not allow:
                expected = "estimation only"
            elif all(x > 0 for x in endpoints):
                expected = "both above zero"
            elif all(x < 0 for x in endpoints):
                expected = "both below zero"
        require(rule == dict(pattern=expected, both_inside_band=narrow))
