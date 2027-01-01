import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import portal
import registry


class Handbook(unittest.TestCase):
    def test_ledger(self):
        records = registry.read_records()
        self.assertTrue(all(x in records for x in ["EXP-0011", "ADR-0012"]))
        self.assertEqual(records["EXP-0008"]["results"]["highlights"], 50)

    def test_unknown_decision_link(self):
        original = json.loads

        def fake(text):
            data = original(text)
            if data["id"] == "ADR-0001":
                data["experiments"] = ["EXP-9999"]
            return data

        with patch.object(registry.json, "loads", fake), self.assertRaises(ValueError):
            registry.read_records()

    def test_git_boundary(self):
        for entry in (
            b"160000 hash 0\tscripts/nested",
            b"120000 hash 0\tlat.md/link.md",
            b"100644 hash 0\tlogs/private.json",
        ):
            with (
                patch.object(portal.subprocess, "check_output", return_value=entry),
                self.assertRaises(ValueError),
            ):
                portal.check_workspace()

    def test_private_text(self):
        with self.assertRaises(ValueError):
            portal.inspect_text("http://" + "localhost:9999", "fixture")

    def test_unknown_page_is_excluded(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            source = folder / "input"
            (source / "lat.md").mkdir(parents=True)
            (source / "lat.md/untracked.md").write_text("synthetic")
            (source / "lat.md/doc.md").write_text("public")
            manifest = folder / "list"
            manifest.write_text(
                json.dumps({"lat.md/doc.md": hashlib.sha256(b"public").hexdigest()})
            )
            with (
                patch.object(portal, "ROOT", source),
                patch.object(portal, "MANIFEST", manifest),
                patch.object(portal, "generate"),
                patch.object(portal, "HANDBOOK_SOURCES", ()),
                patch("components.stage_sources"),
                patch.object(portal, "tracked", return_value=["lat.md/doc.md"]),
            ):
                portal.stage(folder / "site")
                self.assertFalse((folder / "site/lat.md/untracked.md").exists())
                (source / "lat.md/doc.md").write_text("changed")
                with self.assertRaises(ValueError):
                    portal.stage(folder / "site2")
