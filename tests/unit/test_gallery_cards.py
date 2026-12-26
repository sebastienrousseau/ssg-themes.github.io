# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/gallery_cards.py: every list says what theme.json says."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import gallery_cards as gc


def theme(root: Path, slug: str, name: str) -> None:
    folder = root / "themes" / slug
    folder.mkdir(parents=True)
    (folder / "theme.json").write_text(json.dumps({
        "name": slug, "title": name, "category": "music", "description": "Long.", "use_case": f"{name} site",
        "use_case_fr": "Site", "catalogue_description": f"A {name} theme.", "catalogue_description_fr": "Un thème."}), encoding="utf-8")
    (folder / "theme.toml").write_text(f'name = "{name}"\ndescription = "Long."\n', encoding="utf-8")


class Listings(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for slug, name in (("blog", "Blog"), ("ai", "AI"), ("app", "App")):
            theme(self.root, slug, name)
        row = f"| [Old]({gc.ORIGIN}/themes/old/) | x | y |\n"
        (self.root / "README.md").write_text(f"| Component | Purpose | Use case |\n| :--- | :--- | :--- |\n{row}\nAfter\n", encoding="utf-8")
        (self.root / "llms.txt").write_text("## Themes\n\n- old\n\n## Next\n", encoding="utf-8")

    def test_sync_lists_every_theme_a_to_z_and_then_passes(self) -> None:
        self.assertEqual(len(gc.check(self.root)), 2)
        gc.sync(self.root)
        self.assertEqual(gc.check(self.root), [])
        readme = (self.root / "README.md").read_text(encoding="utf-8")
        self.assertLess(readme.index("[AI]"), readme.index("[App]"))
        self.assertLess(readme.index("[App]"), readme.index("[Blog]"))
        self.assertIn(f"| [Blog]({gc.ORIGIN}/themes/blog/) | A Blog theme. | Blog site |\n", readme)
        self.assertNotIn("[Old]", readme)
        self.assertTrue(readme.endswith("\nAfter\n"))

    def test_a_reordered_list_fails(self) -> None:
        gc.sync(self.root)
        path = self.root / "llms.txt"
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        lines[2], lines[3] = lines[3], lines[2]
        path.write_text("".join(lines), encoding="utf-8")
        self.assertEqual(len(gc.check(self.root)), 1)

    def test_theme_toml_and_name_must_agree(self) -> None:
        gc.sync(self.root)
        (self.root / "themes/ai/theme.toml").write_text('name = "Other"\ndescription = "Short."\n', encoding="utf-8")
        self.assertEqual(len(gc.check(self.root)), 2)
        gc.sync(self.root)
        self.assertEqual(gc.check(self.root), [])


if __name__ == "__main__":
    unittest.main()
