# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/generator_fonts.py.

Run with `make test` (python3 -m unittest discover -s tests/unit).
"""

from __future__ import annotations

import base64
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import font_stack
import generator_fonts as gf

SEARCH_CSS = (
    "#ssg-search-btn{font-family:-apple-system,system-ui,sans-serif;font-size:14px}"
    "#ssg-search-btn kbd{font-family:inherit}"
    ".theme{font-family:var(--type-body)}"
)
HIGHLIGHT_CSS = (
    'pre.highlight code{font-family:ui-monospace,SFMono-Regular,"SF Mono",Menlo,'
    'Consolas,"Liberation Mono",monospace;}'
)


def sri(data: bytes) -> str:
    return "sha384-" + base64.b64encode(hashlib.sha384(data).digest()).decode()


class Rewrite(unittest.TestCase):
    def test_search_family_becomes_the_system_stack(self) -> None:
        out = gf.rewrite(SEARCH_CSS)
        self.assertIn(f"font-family:{font_stack.SYSTEM_STACK};", out)
        self.assertNotIn("-apple-system,system-ui,sans-serif", out)

    def test_highlight_family_becomes_the_mono_stack(self) -> None:
        out = gf.rewrite(HIGHLIGHT_CSS)
        self.assertIn(f"font-family:{font_stack.MONO_STACK};", out)
        self.assertNotIn("Liberation Mono", out)

    def test_other_families_are_left_alone(self) -> None:
        out = gf.rewrite(SEARCH_CSS)
        self.assertIn("font-family:inherit", out)
        self.assertIn("font-family:var(--type-body)", out)

    def test_stacks_match_the_enforced_ones(self) -> None:
        self.assertEqual(gf.SYSTEM, font_stack.SYSTEM_STACK)
        self.assertEqual(gf.MONO, font_stack.MONO_STACK)

    def test_idempotent(self) -> None:
        once = gf.rewrite(SEARCH_CSS + HIGHLIGHT_CSS)
        self.assertEqual(gf.rewrite(once), once)


class Run(unittest.TestCase):
    def build(self, root: Path) -> None:
        (root / "t" / "_csp").mkdir(parents=True)
        (root / "t" / "_csp" / "43c1a17b3aee048a.css").write_text(SEARCH_CSS)
        (root / "t" / "_csp" / "aaaaaaaaaaaaaaaa.css").write_text(".x{font-family:-apple-system,system-ui,sans-serif}")
        (root / "highlight.18a792ed.css").write_text(HIGHLIGHT_CSS)
        (root / "t" / "index.html").write_text(
            '<link rel="stylesheet" href="/t/_csp/43c1a17b3aee048a.css" integrity="sha384-OLD" crossorigin="anonymous">'
            '<link rel="stylesheet" href="/highlight.18a792ed.css" integrity="sha384-OLD">'
            '<link rel="stylesheet" href="/t/_csp/aaaaaaaaaaaaaaaa.css" integrity="sha384-KEEP">'
        )

    def test_renames_and_repins(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.build(root)
            files, pages = gf.run(root)
            self.assertEqual((files, pages), (2, 1))
            page = (root / "t" / "index.html").read_text()
            self.assertNotIn("43c1a17b3aee048a", page)
            self.assertNotIn("18a792ed", page)
            # A file without the search widget is not the generator's.
            self.assertIn('aaaaaaaaaaaaaaaa.css" integrity="sha384-KEEP"', page)
            for css in [*root.glob("t/_csp/*.css"), *root.glob("highlight.*.css")]:
                if css.name.startswith("aaaa"):
                    continue
                data = css.read_bytes()
                self.assertIn(f'{css.name}" integrity="{sri(data)}"', page)
                self.assertTrue(css.name.removeprefix("highlight.").startswith(
                    hashlib.sha256(data).hexdigest()[:8]))
            self.assertFalse((root / "t" / "_csp" / "43c1a17b3aee048a.css").exists())

    def test_second_run_changes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.build(root)
            gf.run(root)
            self.assertEqual(gf.run(root), (0, 0))


if __name__ == "__main__":
    unittest.main()
