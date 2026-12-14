import csv, unittest
from pathlib import Path
import tempfile
from pilot import report, paired_pass, score, tasks

roster = (
    "stage,pilot_rank,paper_id,first_reader,both_screens_locked,a_total,b_total".split(
        ","
    )
)
fields = "paper_id,check_id,found_a,found_b,central_1,central_2,central_final,direction_1,direction_2,direction_final,placement_1,placement_2,placement_final,adjudication_ref".split(
    ","
)


def synthetic(
    d,
    w=12,
    both=4,
    extra=0,
    flip=False,
    invalid=False,
    rare=False,
    repeat=False,
    low=False,
):
    d = Path(d)
    with (d / "locked_checks.csv").open("w", newline="") as f, (
        d / "pilot_roster.csv"
    ).open("w", newline="") as g:
        a = csv.writer(f)
        b = csv.writer(g)
        a.writerow(fields)
        b.writerow(roster)
        for i in range(1, 101):
            k = "S%03d" % i
            first = "A" if i % 2 else "B"
            rows = []
            if i <= w:
                rows.append(("weakens", True))
            if i <= both or w < i <= w + 30:
                rows.append(("supports", True))
            if i > 100 - extra:
                rows.append(("weakens", False))
            fa = fb = 0
            for j, (direction, primary) in enumerate(rows):
                one = int(primary or first == "B")
                two = int(primary or first == "A")
                fa += one
                fb += two
                where = "response_only" if ((i % 3 == 0) != flip) else "disclosed"
                if low:
                    where = "unresolved"
                r2 = (
                    ("supports" if direction == "weakens" else direction)
                    if rare
                    else direction
                )
                a.writerow(
                    [k, "Q1" if repeat else "Q" + str(j + 1), one, two]
                    + ["primary"] * 3
                    + [direction, r2, direction]
                    + [where] * 3
                    + ["R" if direction != r2 else ""]
                )
            b.writerow(["training" if invalid else "pilot", i, k, first, "yes", fa, fb])


def run(**params):
    with tempfile.TemporaryDirectory() as d:
        synthetic(d, **params)
        return report(Path(d))


class TestGate(unittest.TestCase):
    def test_regular(self):
        a = run()
        self.assertTrue(
            a["projection_pass"] and a["agreement_pass"] and a["yield_pass"]
        )
        self.assertFalse(a["main_release_authorized"])

    def test_one_below(self):
        self.assertFalse(run(w=7)["projection_pass"])

    def test_threshold(self):
        self.assertTrue(run(w=8, both=3)["projection_pass"])

    def test_low_yield(self):
        self.assertFalse(run(w=4)["yield_pass"])

    def test_pairs(self):
        self.assertFalse(run(both=2)["projection_pass"])

    def test_second_only(self):
        self.assertFalse(run(w=4, extra=5)["yield_pass"])

    def test_unresolved(self):
        self.assertFalse(run(low=True)["yield_pass"])

    def test_training(self):
        self.assertRaises(ValueError, run, invalid=True)

    def test_duplicate(self):
        self.assertRaises(ValueError, run, repeat=True)

    def test_labels(self):
        self.assertFalse(run(rare=True)["agreement_pass"])

    def test_ac1(self):
        data = (
            [("a", "a")] * 15 + [("b", "b")] * 15 + [("a", "b")] * 5 + [("b", "a")] * 5
        )
        self.assertAlmostEqual(score(data, ["a", "b"])["ac1"], 0.5)

    def test_no_ratings(self):
        self.assertFalse(score([], ["a", "b"])["passed"])

    def test_sparse(self):
        out = score(
            [("weakens", "weakens")] * 9 + [("supports", "supports")] * 21,
            tasks["direction"],
            "weakens",
        )
        self.assertTrue(out["review_all_rare_calls"] and out["passed"])

    def test_pair_risk(self):
        self.assertAlmostEqual(paired_pass(0.02), 0.3233143776)

    def test_placement_swap(self):
        self.assertEqual(run()["decision"], run(flip=True)["decision"])

    def test_no_early_release(self):
        self.assertNotIn("contrast", str(run()).lower())


if __name__ == "__main__":
    unittest.main()
