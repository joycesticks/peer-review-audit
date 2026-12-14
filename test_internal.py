"""Internal checks using only invented records. These tests cannot validate the study design."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
from unittest.mock import patch

import pilot
import verify_pilot as verify
from test_pilot import synthetic


class CheckInternal(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        (self.root / "SYNTHETIC.txt").touch()
        synthetic(self.root)

    def test_boundaries_and_stops(self):
        for inputs, outcome in [
            (dict(w=4, extra=5), 0),
            (dict(low=True), 0),
            (dict(rare=True), 1),
            (dict(w=7, both=3), 2),
            (dict(w=8, both=2), 2),
            (dict(w=8, both=3), 3),
            (dict(flip=True), 3),
            (dict(extra=50), 1),
        ]:
            with self.subTest(inputs=inputs):
                synthetic(self.root, **inputs)
                result = verify.verified_report(self.root, expected=verify.fingerprints(self.root))
                self.assertEqual(result["decision"], verify.DECISIONS[outcome])
                self.assertFalse(result["main_release_authorized"])

    def test_exclusions_concealment_and_repeat_only(self):
        synthetic(self.root, extra=1)
        file = self.root / "locked_checks.csv"
        entries = list(verify.rows(file))
        for key in list(entries[0]):
            if key.startswith("central_"):
                entries[0][key] = "indirect"
            if key.startswith(("direction_", "placement_")):
                entries[0][key] = ""
            if key.startswith("direction_"):
                entries[1][key] = "concealed"
        with file.open("w", newline="") as dest:
            writer = csv.DictWriter(dest, fieldnames=list(entries[0]))
            writer.writeheader()
            writer.writerows(entries)
        result = verify.verified_report(self.root, expected=verify.fingerprints(self.root))
        self.assertEqual(
            result["first_pass_known_checks"], {"weakens": 11, "supports": 33}
        )
        self.assertEqual(result["paired_papers"], 3)
        self.assertEqual(result["agreement"]["central"]["n"], 47)
        self.assertEqual(result["agreement"]["direction"]["n"], 45)
        self.assertEqual(result["agreement"]["placement"]["n"], 46)

    def test_ac1_and_rare_label_at_boundary(self):
        # 7 joint calls, 6 single calls and 87 joint negatives give 14/20 = .70
        matrix = Counter({("x", "x"): 7, ("x", "y"): 4, ("y", "x"): 2, ("y", "y"): 87})
        score = verify.agreement(matrix, 3, "x")
        self.assertTrue(score["passed"])
        self.assertEqual(score["positive_agreement"], 0.70)
        self.assertEqual(score["either_reader"], 13)
        self.assertEqual(
            score, pilot.score(list(matrix.elements()), ("x", "y", "z"), "x")
        )
        matrix["x", "y"] += 1
        self.assertFalse(verify.agreement(matrix, 3, "x")["passed"])

    def test_empty_denominator(self):
        self.assertIsNone(verify.agreement(Counter(), 4, "weakens")["ac1"])
        self.assertFalse(verify.agreement(Counter(), 4, "weakens")["passed"])

    def test_disagreement_stops_release(self):
        altered = pilot.report(self.root)
        altered["paired_papers"] += 1
        with patch.object(pilot, "report", return_value=altered), self.assertRaises(
            ValueError
        ):
            verify.verified_report(self.root, expected=verify.fingerprints(self.root))

    def test_source_change_stops_release(self):
        expected = verify.fingerprints(self.root)
        with patch.object(
            verify, "fingerprints", side_effect=[expected, {"a": "new"}]
        ), self.assertRaises(ValueError):
            verify.verified_report(self.root, expected=expected)

    def test_cli_withholds_cross_table_and_ids(self):
        lock = self.root / "synthetic-lock.json"
        lock.write_text(json.dumps(verify.fingerprints(self.root)))
        command = [sys.executable, "-B", verify.__file__, str(self.root),
                   "--lock", str(lock)]
        output = subprocess.check_output(command, text=True)
        self.assertEqual(json.loads(output)["internal_cross_check"], "matched")
        self.assertNotIn("S001", output)
        self.assertNotIn("contrast", output)
        synthetic(self.root, repeat=True)
        lock.write_text(json.dumps(verify.fingerprints(self.root)))
        blocked = subprocess.run(command, text=True, capture_output=True)
        self.assertNotEqual(blocked.returncode, 0)
        self.assertEqual(blocked.stdout, "")
        self.assertNotIn("S001", blocked.stderr)

    def test_projection_probability(self):
        for p in (0.01, 0.02, 0.03, 0.05):
            direct = sum(
                comb(100, k) * p**k * (1 - p) ** (100 - k) for k in range(3, 101)
            )
            self.assertAlmostEqual(pilot.paired_pass(p), direct, places=12)

    def test_different_weightings_can_reverse_direction(self):
        # Each paper gives response-only counts and denominators for weakening and supporting checks.
        data = [(3, 5, 1, 1), (0, 1, 1, 5)]
        a, b, c, d = map(sum, zip(*data))
        pooled = Fraction(a, b) - Fraction(c, d)
        paired = sum(Fraction(i, j) - Fraction(k, l) for i, j, k, l in data) / len(data)
        self.assertEqual((pooled, paired), (Fraction(1, 6), Fraction(-3, 10)))

    def test_negative_sampling_weights(self):
        for n in (0, 1, 4, 5, 6, 147):
            selected = (n + 4) // 5
            weights = [Fraction(n, selected)] * selected if selected else []
            self.assertEqual(sum(weights), n)
        self.assertEqual(selected, 30)


if __name__ == "__main__":
    unittest.main()
