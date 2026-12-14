"""All fixtures are invented. Full-size cases exercise the locked resampling design."""
import unittest
from unittest.mock import patch
from math import isnan
from fractions import Fraction as F
from itertools import product
from dataclasses import replace
import numpy as np

import main_analysis as ma
from check_main import alternative, Reference
from main_demo import (
    demonstration,
    example,
    clustered,
    missing,
    roster,
    verification_fixture,
)
from sensitivity import (
    W,
    S,
    R,
    D,
    U,
    sensitivity,
    describe,
    secondary,
    stratified,
    bounds,
    difference,
)
from validation import (
    verification,
    task_b,
    task_b_reference,
    paper_weights,
    performance,
    POS,
    NEG,
    FLAG,
    ABSTAIN,
)


class FrozenExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = demonstration()

    def test_fixed_draws_and_no_launch(self):
        for k in ("spread", "concentrated", "uneven"):
            r = self.data[k]
            self.assertEqual(
                r["draw_index_sha256"],
                "d33cd3bb37b1c32fb102921a4cb9025fd7d719939b2a0d0f658b023bb24a4063",
            )
            self.assertEqual(
                (r["cross_check"], r["draws"], r["seed"]), ("matched", 10000, 61001)
            )
            self.assertIs(r["main_release_authorized"], False)
            self.assertEqual(r["pooled"]["valid"], 10000)
            self.assertEqual(r["paired"]["valid"], 10000)

    def test_cluster_intervals(self):
        for k, n, lo, hi, rule in [
            ("spread", 100, 7.5268817204, 32.6923076923, "both above zero"),
            ("concentrated", 25, -5.5831551671, 44.4444444444, "report separately"),
        ]:
            r = self.data[k]
            self.assertEqual(r["counts"]["cells"], [32, 68, 12, 88])
            self.assertEqual(r["counts"]["paired_papers"], n)
            self.assertEqual(r["counts"]["zero_classifiable"], 1250 - n)
            for t in ("pooled", "paired"):
                self.assertEqual(r[t]["difference_pp"], 20)
                np.testing.assert_allclose(
                    r[t]["bca95_pp"], [lo, hi], rtol=0, atol=1e-6
                )
            self.assertEqual(r["rule"]["pattern"], rule)
            self.assertEqual(r["reader_impact"]["percent"], 8)

    def test_conflicting_results(self):
        r = self.data["uneven"]
        self.assertAlmostEqual(r["pooled"]["difference_pp"], 200 / 7)
        self.assertAlmostEqual(r["paired"]["difference_pp"], -30)
        self.assertGreater(r["pooled"]["bca95_pp"][0], 0)
        self.assertLess(r["paired"]["bca95_pp"][1], 0)
        self.assertEqual(r["rule"]["pattern"], "report separately")

    def test_verification_only_effect(self):
        x = self.data["model_a"]
        self.assertEqual(x["weighted_cells"], [1, 3, 0, 1])
        self.assertEqual(x["weighted_difference_pp"], 25)
        self.assertEqual(x["model"]["miss"]["percent"], 75)
        self.assertEqual(x["model"]["miss_with_abstentions"]["percent"], 80)
        self.assertEqual(x["new_checks"][0]["count"], 1)


class Inference(unittest.TestCase):
    def test_paper_copies_and_zero_papers(self):
        rows = [(3, 2, 1, 0), (0, 1, 1, 4), (0, 0, 0, 0)]
        grid, scale = ma.table(rows)
        x = ma.statistics(grid[[0, 0, 1]].sum(axis=0)[None, :], scale)[0]
        np.testing.assert_allclose(x, [6 / 11 - 3 / 7, (-0.4 - 0.4 - 0.2) / 3])
        self.assertTrue(np.isnan(ma.statistics(grid[[2]], scale)).all())

    def test_very_different_denominators(self):
        rows = [
            (1, i - 1, 0, 1)
            for i in (97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149)
        ]
        grid, scale = ma.table(rows)
        self.assertGreater(scale, 2**63)
        test = ma.statistics(grid.sum(axis=0)[None, :], scale)[0]
        np.testing.assert_allclose(test, alternative(dict.fromkeys(rows, 1)))

    def test_bad_counts(self):
        for rows in (
            [],
            [(1, 2, 3)],
            [(1, -1, 4, 2)],
            [(True, 0, 0, 0)],
            [(1.0, 1, 1, 1)],
        ):
            with self.assertRaises(ValueError):
                ma.run(rows)
        with self.assertRaises(OverflowError):
            ma.table([(10**11, 2, 3, 4)])

    def test_undefined_directions_and_jackknife(self):
        result = ma.run([(2, 0, 0, 1)] + [(0, 0, 0, 0)] * 7)
        for k in ("pooled", "paired"):
            self.assertIsNone(result[k]["bca95_pp"])
            self.assertIn("undefined_jackknife", result[k]["withheld"])
            self.assertIn("roster_size", result[k]["withheld"])
            self.assertGreater(result[k]["failed"], 500)
        result = ma.run([(1, 1, 0, 0)] * 3)
        self.assertEqual(result["pooled"]["failed"], 10000)
        self.assertIsNone(result["paired"]["difference_pp"])

    def test_degenerate_even_with_both_labels(self):
        x = ma.run([(1, 1, 1, 1)] * 40 + [(0, 0, 0, 0)] * 1210)
        for k in ("pooled", "paired"):
            self.assertIn("constant_bootstrap", x[k]["withheld"])
            self.assertIsNone(x[k]["upper_below_10"])

    def test_jackknife_and_midrank(self):
        v = np.array([-1.0, 0.0, 0.0, 1.0])
        np.testing.assert_allclose(
            ma.adjusted_probs(0.0, v, v), [0.025, 0.975], atol=1e-12
        )
        self.assertIsNone(ma.adjusted_probs(0.0, v, np.ones(4)))
        self.assertIsNone(ma.adjusted_probs(2.0, v, v))

    def test_draw_boundary_and_margins(self):
        dist = np.linspace(-0.5, 0.5, 10000)
        jack = np.linspace(-0.01, 0.01, 1250)
        counts = dict(
            histories=1250,
            cells=[1, 29, 29, 1],
            checks=[30, 30],
            papers=[20, 20],
            paired_cells=[1, 19, 19, 1],
            paired_papers=20,
        )
        dist[:500] = np.nan
        for kind in ("pooled", "paired"):
            self.assertIsNotNone(ma.interval(0.0, dist, jack, counts, kind)["bca95_pp"])
        for key, val in (("checks", [29, 30]), ("papers", [20, 19])):
            self.assertIn(
                "pooled_minimum",
                ma.interval(0.0, dist, jack, {**counts, key: val}, "pooled")[
                    "withheld"
                ],
            )
        counts["paired_papers"] = 19
        self.assertIn(
            "paired_minimum", ma.interval(0.0, dist, jack, counts, "paired")["withheld"]
        )
        dist[500] = np.nan
        self.assertIn(
            "draw_failures", ma.interval(0.0, dist, jack, counts, "pooled")["withheld"]
        )

    def test_headline_thresholds(self):
        def rule(a, b, ok=True):
            return ma.interpretation(a, b, confirmation_allowed=ok)

        self.assertEqual(rule([1, 4], [2, 8], False)["pattern"], "estimation only")
        self.assertEqual(rule([-5, -1], [-7, -3])["pattern"], "both below zero")
        self.assertEqual(rule([0, 1], [1, 4])["pattern"], "report separately")
        self.assertTrue(rule([-9, 3], [-4, 4])["both_inside_band"])
        self.assertFalse(rule([-10, 3], [-1, 1])["both_inside_band"])
        self.assertFalse(rule([2, 10], [-1, 1])["both_inside_band"])
        self.assertIsNone(rule(None, [-1, 1])["both_inside_band"])

    def test_stop_on_disagreement(self):
        with patch(
            "check_main.alternative", return_value=(0.17, 0.17)
        ), self.assertRaises(ValueError):
            ma.run([(1, 0, 1, 0)])
        with self.assertRaises(ValueError):
            Reference([(1, 0, 0, 1)]).compare_draws(np.array([[0]]), [[0.0, 0.0]])


class Sensitivity(unittest.TestCase):
    def test_known_bounds_and_redaction(self):
        h, c = missing()
        r = sensitivity(h, c)
        for key, x, tables in [
            ("redaction_bounds", 100 / 6, 2),
            ("all_missing_bounds", 100 / 3, 4),
        ]:
            self.assertAlmostEqual(r[key]["lower_pp"], -x)
            self.assertAlmostEqual(r[key]["upper_pp"], x)
            self.assertEqual(r[key]["defined"], tables)
        self.assertEqual(r["secondary"]["denominator"], 2)

    def test_incomplete_directions_against_brute_force(self):
        h, c = missing()
        c = c[:4] + [
            replace(c[4], direction="concealed", in_reply=False),
            replace(c[5], direction="unclear", placement=D),
        ]
        possible = set()
        for x, y in product([None, 0, 1, 2, 3], [None, 1, 3]):
            t = [1, 1, 1, 1]
            for z in (x, y):
                if z is not None:
                    t[z] += 1
            possible.add(tuple(t))
        lo, hi = min(map(difference, possible)), max(map(difference, possible))
        r = bounds(c)
        self.assertEqual(r["tables"], len(possible))
        self.assertAlmostEqual(r["lower_pp"], float(100 * lo))
        self.assertAlmostEqual(r["upper_pp"], float(100 * hi))
        with self.assertRaises(OverflowError):
            bounds(c, max_states=2)
        self.assertIsNone(bounds(c[:1])["upper_pp"])

    def test_unknown_qualification(self):
        h, c = missing()
        x = secondary([replace(c[0], qualification=U), c[1], c[4]])
        self.assertEqual(
            (x["numerator"], x["denominator"], x["unknown_either"]), (0, 1, 2)
        )
        self.assertEqual(x["qualification_scenarios_pct"], [0.0, 50.0])
        self.assertIsNone(secondary([])["percent"])

    def test_equal_weights_and_mh(self):
        x = describe([(3, 2, 1, 0), (0, 1, 1, 4), (1, 0, 0, 0)])
        self.assertAlmostEqual(x["equal_paper_pp"], 100 * ((0.6 + 1) / 3 - 0.6))
        self.assertEqual(x["paired_pp"], -30)
        x = stratified({"a": [2, 0, 0, 2], "b": [0, 4, 4, 0], "c": [1, 1, 0, 0]})
        self.assertAlmostEqual(x["mh_pp"], -100 / 3)
        self.assertEqual(x["omitted"], ["c"])
        self.assertIsNone(stratified({"a": [1, 1, 0, 0]})["mh_pp"])

    def test_predefined_subgroups_and_repeat_only(self):
        h, c = missing()
        c[0] = replace(c[0], round_number=2, kind="new_experiment", unmasking=True)
        c[1] = replace(c[1], anchor="indirect")
        c[2] = replace(c[2], first_pass=False)
        c[3] = replace(c[3], direction="mixed", in_reply=False)
        out = sensitivity(h, c)
        self.assertEqual(out["primary"]["cells"], [1, 0, 0, 0])
        a = out["alternatives"]
        self.assertEqual(a["mixed_as_weakening"]["cells"], [1, 1, 0, 0])
        self.assertEqual(a["including_indirect"]["cells"], [1, 1, 0, 0])
        for name in ("confirmed", "later_round", "new_experiment", "reply_contained"):
            self.assertEqual(a[name]["cells"], [1, 0, 0, 0])
        for name in (
            "none",
            "masking_intact",
            "complete_mandatory",
            "first_round",
            "direct_original",
        ):
            self.assertEqual(a[name]["cells"], [0, 0, 0, 0])

    def test_duplicates_and_inconsistent_labels(self):
        h, c = missing()
        for papers, checks in [
            (h + h, c),
            (h, c + c),
            (h[1:], c),
            (h, [replace(c[0], in_reply=False)]),
            (h, [replace(c[0], direction="unknown")]),
            (h, [replace(c[0], first_pass=1)]),
        ]:
            with self.assertRaises(ValueError):
                sensitivity(papers, checks)

    def test_paired_characteristics_and_direction_rates(self):
        h, c = clustered(4)
        data = sensitivity(h, c)
        self.assertEqual(data["primary"]["weakening_pct"], 32.0)
        self.assertEqual(data["primary"]["supporting_pct"], 12.0)
        paired = data["paired_characteristics"]
        self.assertEqual(sum(paired["versions"].values()), 25)
        self.assertEqual(sum(paired["classified_checks_by_type"].values()), 200)
        self.assertEqual(paired["complete_mandatory"], 18)
        self.assertIsNone(describe([[0, 0, 0, 0]])["weakening_pct"])

    def test_empty_paper_set_membership_is_preserved(self):
        out = sensitivity(roster(1250), [])
        self.assertEqual(out["primary"]["classified_per_paper"], {0: 1250})
        self.assertIsNone(out["primary"]["paired_pp"])
        self.assertIsNone(out["secondary"]["percent"])


class Validation(unittest.TestCase):
    def test_sampling_and_rounding(self):
        for n in (0, 1, 4, 5, 6, 147):
            pred = {i: NEG for i in range(n)}
            pred[-1] = FLAG
            pred[-2] = ABSTAIN
            verified = {-1, -2} | set(range((n + 4) // 5))
            w = paper_weights(pred, verified)
            self.assertEqual(sum(w.values()), n + 2)
            self.assertEqual(
                w[-1],
                w[-2],
            )
            if n == 147:
                self.assertEqual(w[0], F(49, 10))

    def test_task_a_reference_and_stratum_checks(self):
        h, c, p, r = verification_fixture()
        for key in (h[0].paper, h[1].paper, h[2].paper):
            with self.assertRaises(ValueError):
                verification(h, c, p, {k: v for k, v in r.items() if k != key})
        with self.assertRaises(ValueError):
            verification(h, c, p, {**r, h[2].paper: NEG})
        with self.assertRaises(ValueError):
            verification(h, c + [replace(c[-1], key="new", first_pass=False)], p, r)
        self.assertEqual(sensitivity(h, c)["primary"]["cells"], [1, 0, 1, 1])

    def test_task_b_logic_and_keys(self):
        h, c = missing()
        self.assertEqual(task_b_reference(c[0]), POS)
        self.assertEqual(task_b_reference(c[4]), U)
        self.assertEqual(
            task_b_reference(replace(c[4], qualification="qualified")), NEG
        )
        self.assertEqual(task_b_reference(replace(c[0], direction="mixed")), U)
        self.assertEqual(task_b_reference(replace(c[1], direction="unclear")), NEG)
        with self.assertRaises(ValueError):
            task_b(h, c, {})

    def test_binary_ratios(self):
        p = dict(a=FLAG, b=FLAG, c=NEG, d=ABSTAIN, e=FLAG)
        r = dict(a=POS, b=NEG, c=NEG, d=POS, e=U)
        y = performance(p, r, dict(a=1, b=1, c=4, d=1, e=1))
        self.assertEqual(y["false_positive"]["percent"], 20)
        self.assertEqual(y["rejected_flags"]["percent"], 50)
        self.assertEqual(y["miss_with_abstentions"]["percent"], 50)
        self.assertIsNone(performance({1: ABSTAIN}, {1: U}, {1: 1})["miss"]["percent"])


if __name__ == "__main__":
    unittest.main()
