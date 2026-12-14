"""Fictional pre-run changes, input validation and decision-team masking."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import verify_pilot as verify
from test_pilot import synthetic


class LockedDecision(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "SYNTHETIC.txt").touch()
        synthetic(self.root)
        self.expected = verify.fingerprints(self.root)
        self.lock = self.root / "test-lock.json"
        self.lock.write_text(json.dumps(self.expected))

    def cli(self, *args):
        return subprocess.run(
            [sys.executable, "-B", verify.__file__, str(self.root), *args],
            capture_output=True, text=True,
        )

    def test_preexisting_replacement_rejected_before_analysis(self):
        synthetic(self.root, flip=True)
        with patch.object(verify.pilot, "report") as call, self.assertRaises(ValueError):
            verify.verified_report(self.root, expected=self.expected)
        call.assert_not_called()

    def test_either_file_changed_no_summary(self):
        for name in verify.FILES:
            file = self.root / name
            original = file.read_bytes()
            file.write_bytes(original + b"\n")
            result = self.cli("--lock", self.lock, "--decision-only")
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
            self.assertIn("HOLD", result.stderr)
            self.assertNotIn("S001", result.stderr)
            file.write_bytes(original)

    def test_missing_or_invalid_lock(self):
        for args in ((), ("--lock", self.root / "absent.json")):
            blocked = self.cli(*args)
            self.assertNotEqual(blocked.returncode, 0)
            self.assertEqual(blocked.stdout, "")
        for bad in (None, [], {}, {"extra": "0" * 64, **self.expected},
                    {**self.expected, verify.FILES[0]: "abc"}):
            with self.assertRaises(ValueError):
                verify.verified_report(self.root, expected=bad)

    def test_duplicate_lock_fields(self):
        prefix = json.dumps(self.expected)[:-1]
        self.lock.write_text(prefix + ', "locked_checks.csv": "dup"}')
        with self.assertRaises(ValueError):
            verify.load_lock(self.lock)

    def test_decision_copy_omits_private_fields(self):
        report = verify.verified_report(self.root, expected=self.expected)
        report["unanticipated"] = "test_secret"
        report["agreement"]["direction"]["unanticipated"] = "test_secret"
        out = verify.decision_copy(report)
        for k in ("test_secret", "either_reader", "source_hashes", "S001"):
            self.assertNotIn(k, json.dumps(out))
        self.assertEqual(out["decision"], report["decision"])
        self.assertFalse(out["main_release_authorized"])
        cli = self.cli("--lock", self.lock, "--decision-only")
        self.assertEqual(cli.returncode, 0)
        self.assertEqual(json.loads(cli.stdout), out)

    def test_changed_placement_does_not_reveal_contrast(self):
        # Rebuild the synthetic lock for a completely separate invented exercise.
        def decision():
            locked = verify.fingerprints(self.root)
            return verify.decision_copy(verify.verified_report(self.root, expected=locked))
        a = decision()
        synthetic(self.root, flip=True)
        b = decision()
        self.assertEqual(a, b)

    def test_malformed_input_still_rejected_with_matching_hashes(self):
        path = self.root / verify.FILES[1]
        with path.open(newline="") as source:
            original = list(csv.reader(source))
        for change in ("unapproved_column", "short_row", "duplicate", "extra_cell"):
            rows = [list(row) for row in original]
            if change == "unapproved_column":
                rows[0].append("notes")
                for row in rows[1:]:
                    row.append("private")
            elif change == "short_row":
                rows[1].pop()
            elif change == "duplicate":
                rows[0][-1] = rows[0][0]
            else:
                rows[1].append("surplus")
            with path.open("w", newline="") as dest:
                csv.writer(dest).writerows(rows)
            with self.subTest(change=change), self.assertRaises(ValueError):
                verify.verified_report(self.root, expected=verify.fingerprints(self.root))


if __name__ == "__main__":
    unittest.main()
