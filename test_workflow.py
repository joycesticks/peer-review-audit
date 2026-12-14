"""Offline tests only."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from demo import fake_ncbi, packet, reply, mock_result
from extract import build, prepare, read_pages, reconcile, validate
from retrieve import UTC, build as get_frame, check_registration, order_key


class Workflow(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_frame_replay(self):
        records = list(get_frame(fake_ncbi))
        self.assertEqual([r["retained_pmid"] for r in records], ["7", "", "7"])
        self.assertEqual(records[1]["possible_exclusion"], "missing DOI")

    def test_query_drift(self):
        def wrong(name, params):
            return fake_ncbi(name, params).replace(b"Mice", b"Other")

        with self.assertRaises(ValueError):
            list(get_frame(wrong))

    def test_partition_mismatch(self):
        def wrong(name, params):
            raw = fake_ncbi(name, params)
            if params.get("retmax") == 0:
                return raw.replace(b'"count": "3"', b'"count": "5"')
            return raw

        with self.assertRaises(ValueError):
            list(get_frame(wrong))

    def test_registration_day(self):
        args = ("2026-01-04T01:00:00Z", "https://osf.io/example/")
        check_registration(*args, dt.datetime(2026, 1, 5, tzinfo=UTC))
        with self.assertRaises(ValueError):
            check_registration(*args, dt.datetime(2026, 1, 4, tzinfo=UTC))

    def test_order(self):
        x = order_key("https://doi.org/10.0000/ABC", 9, "A" * 128)
        self.assertEqual(x, order_key("10.0000/abc", 9, "a" * 128))
        self.assertNotEqual(x, order_key("10.0000/abc", 9, "a" * 128, True))

    def test_roundtrip(self):
        for task in "AB":
            req, meta = prepare(packet(self.root, task), self.root, task)
            result = list(
                reconcile({req["custom_id"]: meta}, [reply(mock_result(task))])
            )
            self.assertFalse(result[0]["validation_failure"])

    def test_no_labels(self):
        row = packet(self.root, "A")
        row["placement"] = "response only"
        with self.assertRaises(ValueError):
            prepare(row, self.root, "A")

    def test_no_article_in_screen(self):
        with self.assertRaises(ValueError):
            r = packet(self.root, "B")
            prepare(
                {k: r[k] for k in ("record_id", "documents", "complete")},
                self.root,
                "A",
            )

    def test_reject_placement_leak(self):
        _, meta = prepare(packet(self.root, "A"), self.root, "A")
        result = mock_result("B")
        result["task"] = "A"
        with self.assertRaises(ValueError):
            validate(result, meta)

    def test_requires_permission(self):
        row = packet(self.root, "A")
        row["documents"][0]["permitted"] = False
        with self.assertRaises(ValueError):
            prepare(row, self.root, "A")

    def test_missing_ledger(self):
        row = packet(self.root, "B")
        row.pop("lock_sha256")
        with self.assertRaises(ValueError):
            prepare(row, self.root, "B")

    def test_no_evidence(self):
        for task in "AB":
            row = packet(self.root, task)
            row["complete"] = False
            _, meta = prepare(row, self.root, task)
            result = mock_result(task)
            if task == "A":
                result.update(decision="negative", matches=[])
            with self.assertRaises(ValueError):
                validate(result, meta)

    def test_failures(self):
        _, meta = prepare(packet(self.root, "B"), self.root, "B")
        x = reply(mock_result("B"))
        key = x["custom_id"]
        ledger = {key: meta}
        with self.assertRaises(ValueError):
            list(reconcile(ledger, [x, x]))
        x["response"]["body"]["model"] = "other"
        for returned in ([], [x], [dict(custom_id=key, error="failure")]):
            y = next(reconcile(ledger, returned))
            self.assertTrue(y["validation_failure"])
            self.assertEqual("abstain", y["prediction"]["decision"])

    def test_misordered(self):
        ledger = {}
        outputs = []
        for task in "AB":
            req, meta = prepare(packet(self.root, task), self.root, task)
            ledger[req["custom_id"]] = meta
            outputs.insert(0, reply(mock_result(task)))
        self.assertEqual(
            ["A", "B"], [x["prediction"]["task"] for x in reconcile(ledger, outputs)]
        )

    def test_duplicate_requests(self):
        row = packet(self.root, "A")
        manifest = self.root / "test.json"
        manifest.write_text(json.dumps([row, row]))
        with self.assertRaises(ValueError):
            build(manifest, "A", self.root / "out")
        self.assertFalse((self.root / "out" / "requests.jsonl").exists())

    def test_pdf(self):
        try:
            import pypdf, pypdfium2, PIL
        except ImportError:
            self.skipTest("Install optional PDF dependencies")
        path = self.root / "blank.pdf"
        writer = pypdf.PdfWriter()
        writer.add_blank_page(width=250, height=150)
        writer.add_blank_page(width=150, height=250)
        writer.write(path)
        import base64, io
        from PIL import Image

        pictures = [
            Image.open(io.BytesIO(base64.b64decode(data))).size
            for _, data in read_pages(path)
        ]
        self.assertEqual([(450, 270), (270, 450)], pictures)


if __name__ == "__main__":
    unittest.main()
