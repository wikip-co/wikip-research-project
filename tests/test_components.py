import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import components


class Component(unittest.TestCase):
    def test_both_views_link_source_without_copying_it(self):
        data = {
            "lat.md/lat.md": b"[[entry.py#handle]] [[details]]",
            "lat.md/details.md": b"![Map](../docs/diagrams/flow.png)",
            "docs/diagrams/flow.png": b"data",
        }
        for combined in [True, False]:
            with patch.object(
                components, "git", return_value=b"# hidden\ndef handle(): pass"
            ):
                result = components.transform(None, "wikip.co", "abc", data, combined)
            output = b"".join(result.values())
            self.assertIn(b"/abc/entry.py#L2", output)
            self.assertNotIn(b"hidden", output)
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
            b"![x](../docs/diagrams/leak.png)",
        ]:
            with self.assertRaises(ValueError):
                components.transform(
                    None, "research-dashboard", "abc", {"lat.md/lat.md": link}, False
                )

    def test_no_content_site(self):
        self.assertNotIn("content", components.NAMES)
