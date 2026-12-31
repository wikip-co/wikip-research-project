import json
import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import briefing


class Checks(unittest.TestCase):
    def test_config_is_data(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "settings"
            path.write_text(
                f'WORKSPACE_ROOT="{d}"\nSCHOLAR_ALERTS_DB="$WORKSPACE_ROOT/test.db"\nRESEARCH_POLICY_FILE=$(touch {d}/bad)\nSECRET=fixture'
            )
            with patch.dict(
                os.environ, {"RESEARCH_PIPELINE_ENV": str(path)}, clear=True
            ):
                values, present = briefing.config()
            self.assertTrue(present)
            self.assertNotIn("SECRET", values)
            self.assertNotIn("RESEARCH_POLICY_FILE", values)
            self.assertEqual(values["SCHOLAR_ALERTS_DB"], d + "/test.db")
            self.assertFalse((Path(d) / "bad").exists())

    def test_missing_databases_are_not_created(self):
        with tempfile.TemporaryDirectory() as d:
            result = briefing.queues(
                {"DASH_STATE": d, "SCHOLAR_ALERTS_DB": d + "/missing.db"}
            )
            self.assertEqual(result["desk"]["state"], "missing")
            self.assertEqual(list(Path(d).iterdir()), [])

    def test_reject_mutation_and_hide_content(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "sample.db"
            db = sqlite3.connect(path)
            db.execute("create table private(data)")
            db.close()
            self.assertEqual(
                briefing.database(path, {"x": "DROP TABLE private"}),
                {"state": "unavailable"},
            )
            self.assertEqual(
                briefing.database(path, {"n": "SELECT count(*) FROM private"}), {"n": 0}
            )
            (Path(d) / "tasks.json").write_text('[{"private":"text"}]')
            self.assertEqual(
                briefing.comparisons(Path(d)), {"total": 1, "saved": 0, "pending": 1}
            )

    def test_github_filters_bodies(self):
        response = [
            [{"number": 9, "pull_request": {}, "body": "untrusted"}, {"number": 2}]
        ]
        with patch.object(briefing, "command", return_value=json.dumps(response)):
            self.assertEqual(briefing.github("content"), {"pulls": [9], "issues": [2]})

    def test_local_default(self):
        with (
            patch.object(briefing, "github", side_effect=AssertionError),
            patch.object(briefing, "workspace", return_value={}),
        ):
            context = briefing.context()
            self.assertNotIn("github", context)
            self.assertEqual(
                set(context["active_followups"]),
                {row["record"] for row in context["work"]["work"]},
            )
            self.assertTrue(
                all(
                    briefing.read_records()[key]["status"] == "proposed"
                    for key in context["proposed_experiments"]
                )
            )

    def test_invalid_dashboard_port(self):
        with (
            patch.object(
                briefing, "config", return_value=({"DASH_PORT": "70000"}, True)
            ),
            self.assertRaises(ValueError),
        ):
            briefing.doctor()
