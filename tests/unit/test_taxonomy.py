# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/taxonomy.py and config/taxonomy.json."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import taxonomy

WORDS = taxonomy.load()


def demo(folder: str, pages: dict[str, str]) -> Path:
    for path, body in pages.items():
        page = Path(folder) / path / "index.html"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(f"<html><head></head><body><main>{body}</main></body></html>", encoding="utf-8")
    return Path(folder)


class Taxonomy(unittest.TestCase):
    def test_the_repository_passes(self) -> None:
        self.assertEqual(taxonomy.check(), [])

    def test_every_category_and_tag_is_named_in_both_languages(self) -> None:
        for kind in ("categories", "tags"):
            for key, entry in WORDS[kind].items():
                self.assertTrue(entry["en"] and entry["fr"], key)
            for language in ("en", "fr"):
                names = [entry[language] for entry in WORDS[kind].values()]
                self.assertEqual(len(names), len(set(names)), f"two {kind} share a {language} name")

    def test_an_empty_demo_earns_no_tag(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(taxonomy.tags(demo(tmp, {"": "<h1>Hello</h1><p>Nothing here.</p>"}), WORDS), [])

    def test_a_table_and_a_video_are_not_confused(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            found = taxonomy.tags(demo(tmp, {"": '<h1>Film</h1><video src="a.mp4"></video>'}), WORDS)
            self.assertIn("video", found)
            self.assertNotIn("pricing", found)


if __name__ == "__main__":
    unittest.main()
