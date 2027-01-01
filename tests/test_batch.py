import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from aggregate import compare, summarize


class Batch(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.folder = self.root / "batch/case000/sections"
        self.folder.mkdir(parents=True)
        h = "b" * 64
        doi = "10.test/private"
        self.write(self.root / "blind.json", [{"doi": doi}])
        self.write(
            self.folder / "packet.json",
            {
                "body_markdown": "private",
                "doi": doi,
                "archive_sha256": h,
                "coverage": "abstract",
            },
        )
        self.write(self.folder / "verify.json", {"ok": True, "result": {"sha256": h}})
        self.doc = {
            "sha256": h,
            "digest": "digest",
            "doi": doi,
            "rejected": 2,
            "items": [{"quote": "private", "start": 0, "end": 7, "highlight": True}],
        }
        self.score = {
            "case": 0,
            "outcome": "suggestions",
            "count": 1,
            "highlighted": 1,
            "coverage": "abstract",
            "invalid": 2,
            "seconds": 0.5,
            "extra": "private",
        }

    def write(self, path, data):
        path.write_text(json.dumps(data))

    def run_batch(self):
        self.write(self.folder / "suggestions.json", self.doc)
        self.write(self.root / "scores", self.score)
        return summarize(self.root, lambda path: "digest")

    def test_only_counters_and_hash(self):
        result = self.run_batch()
        self.assertNotIn("private", json.dumps(result))
        self.assertEqual(result["results"]["quotes_matched"], 1)
        self.assertEqual(result["results"]["invalid_bindings"], 2)
        compare(
            result, {**result, "results": {**result["results"], "closing_match": 0}}
        )
        with self.assertRaises(ValueError):
            compare(result, {**result, "input_sha256": "0" * 64})

    def test_bad_spans(self):
        for change in [
            {"start": -7},
            {"end": 8},
            {"quote": "other"},
            {"highlight": False},
        ]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.doc["items"][0] = dict(
                    {"quote": "private", "start": 0, "end": 7, "highlight": True},
                    **change,
                )
                self.run_batch()

    def test_invalid_binding(self):
        for key in ("sha256", "digest", "doi"):
            old = self.doc[key]
            self.doc[key] = "invalid"
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.run_batch()
            self.doc[key] = old

    def test_partial_source_stays_in_denominator(self):
        self.score = {"case": 0, "outcome": "partial_source"}
        counts = self.run_batch()["results"]
        self.assertEqual(
            (counts["incoming"], counts["unavailable"], counts["suggestions"]),
            (1, 1, 0),
        )

    def test_invalid_scores(self):
        original = self.score
        for change in [
            {"case": 1},
            {"outcome": "unknown"},
            {"count": 2},
            {"seconds": -1},
        ]:
            self.score = original | change
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.run_batch()
