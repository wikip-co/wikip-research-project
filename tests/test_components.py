import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import components
import portal


class Component(unittest.TestCase):
    def test_both_views_use_reviewed_source_and_preserve_symbols(self):
        data = {
            "lat.md/lat.md": b"[[entry.py#handle]] [[details]]",
            "lat.md/details.md": b"![Map](../docs/diagrams/flow.png)",
            "docs/diagrams/flow.png": b"data",
            "entry.py": b"# @lat: [[lat.md/operation#Start]]\ndef handle(): pass",
        }
        for combined in [True, False]:
            result = components.transform(None, "wikip.co", "abc", data, combined)
            output = b"".join(result.values())
            path = "wikip.co/entry.py" if combined else "entry.py"
            self.assertIn(f"[[{path}#handle]]".encode(), output)
            ref = b"components/wikip-co-operation" if combined else b"operation"
            self.assertIn(b"[[lat.md/" + ref + b"#Start]]", result[path])
            self.assertIn(
                b"[[wikip-co-details]]" if combined else b"[[details]]", output
            )
            self.assertIn(
                "lat.md/assets/wikip-co-flow.png"
                if combined
                else "lat.md/assets/flow.png",
                result,
            )

    def test_reject_implicit_file_import(self):
        for link in [
            b"![x](../other.png)",
            b"[[../leak]]",
            b"[[private.py]]",
            b"[[.env]]",
            b"[[logs/trial.db]]",
            b"![x](../docs/diagrams/leak.png)",
        ]:
            with self.assertRaises(ValueError):
                components.transform(
                    None, "research-dashboard", "abc", {"lat.md/lat.md": link}, False
                )

    def test_source_screen(self):
        portal.inspect_source("http://127.0.0.1:8080", "loopback default")
        for s in (
            "/home/example/data",
            "http://192.168.1.2",
            "a\x00b",
            "github_pat_" + "x" * 30,
        ):
            with self.assertRaises(ValueError):
                portal.inspect_source(s, "fixture")

    def test_export_rejects_changed_extra_or_missing_source(self):
        with tempfile.TemporaryDirectory() as d:
            site = Path(d)
            folder = site / "@ui/data/source-files"
            folder.mkdir(parents=True)
            (folder / "sample.json").write_text(
                json.dumps({"path": "entry.py", "content": "changed"})
            )
            for source in ({}, {"entry.py": b"original"}, {"other.py": b"changed"}):
                with self.assertRaisesRegex(ValueError, "source files"):
                    portal.verify_sources(site, components.hashes(source))

    def test_shell_preview_in_graph(self):
        with tempfile.TemporaryDirectory() as d:
            site = Path(d) / "test"
            data = site / "@ui/data"
            data.mkdir(parents=True)
            (data / "graph.json").write_text("{}")
            graph = {
                "nodes": [{"id": "document:components/test.md", "outDegree": 0}],
                "edges": [],
            }
            routes = {
                json.dumps(["launch", "", "lat.md/components/test#Run", 5, 0]): {}
            }
            manifest = {"graph": "@ui/data/graph.json", "sources": routes}
            tag = '<script id="lat-static-bootstrap" type="application/json">'
            page = site / "index.html"
            initial = {
                "manifest": manifest,
                "responses": {"/@ui/api/graph": graph, "example": "</script>"},
            }
            page.write_text(
                tag + json.dumps(initial).replace("<", r"\u003c") + "</script>"
            )
            for _ in range(2):
                portal.complete_graph(site, manifest, graph)
            html = page.read_text()
            self.assertEqual(html.count("</script>"), 1)
            updated = json.loads(html.removeprefix(tag).removesuffix("</script>"))
            self.assertEqual(updated["manifest"], manifest)
            self.assertEqual(updated["responses"]["/@ui/api/graph"], graph)
            self.assertEqual(updated["responses"]["example"], "</script>")
            self.assertEqual(len(graph["edges"]), 1)
            self.assertEqual(graph["nodes"][0]["outDegree"], 1)
            self.assertIn("/test/@ui/code/launch/", graph["nodes"][1]["url"])
            self.assertEqual(json.loads((site / manifest["graph"]).read_text()), graph)

    def test_locked_import_rejects_divergent_guide_and_keeps_code_separate(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            doc = "lat.md/components/tool.md"
            script = "tool/main.py"
            result = {doc: b"approved", script: b"pass"}
            with (
                patch.object(components, "NAMES", ["tool"]),
                patch.object(components, "locked_guide", return_value=result),
            ):
                with self.assertRaisesRegex(ValueError, "Guide differs"):
                    components.stage_sources(root, components.hashes({doc: b"stale"}))
                inventory = components.hashes({doc: b"approved"})
                components.stage_sources(root, inventory)
                self.assertEqual(inventory, components.hashes(result))
                self.assertEqual((root / script).read_bytes(), b"pass")
                self.assertFalse((root / doc).exists())

    def test_no_content_site(self):
        self.assertNotIn("content", components.NAMES)
