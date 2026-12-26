# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/edge_files.py: redirects, upload rules, limits."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import edge_files

ORIGIN = "https://themes.example.org"


class EdgeFiles(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.public = Path(temporary.name)
        self.page("new", "<h1>New</h1>")
        self.page("old", f'<meta http-equiv="refresh" content="0; url={ORIGIN}/new/">')

    def page(self, folder: str, html: str) -> None:
        (self.public / folder).mkdir(parents=True, exist_ok=True)
        (self.public / folder / "index.html").write_text(html, encoding="utf-8")

    def test_a_redirect_page_becomes_a_301_and_others_do_not(self) -> None:
        (self.public / "_headers").write_text("x", encoding="utf-8")
        (self.public / "new/_headers").write_text("x", encoding="utf-8")
        (self.public / "new/CNAME").write_text("x", encoding="utf-8")
        self.assertEqual(edge_files.main(["", ORIGIN, str(self.public)]), 0)
        self.assertEqual((self.public / "_redirects").read_text(encoding="utf-8"), "/old/ /new/ 301\n")
        self.assertIn("_headers", (self.public / ".assetsignore").read_text(encoding="utf-8").splitlines())
        self.assertFalse((self.public / "_headers").exists())
        self.assertTrue((self.public / "new/_headers").exists())
        self.assertFalse((self.public / "new/CNAME").exists())

    def test_a_loop_is_refused(self) -> None:
        self.page("loop", f'<meta http-equiv="refresh" content="0; url={ORIGIN}/loop/">')
        with self.assertRaisesRegex(ValueError, "redirects to itself"):
            edge_files.redirects(self.public, ORIGIN)

    def test_the_redirect_limit(self) -> None:
        self.assertEqual(edge_files.over_limits(self.public, ["x"] * edge_files.MAX_REDIRECTS), [])
        self.assertEqual(len(edge_files.over_limits(self.public, ["x"] * (edge_files.MAX_REDIRECTS + 1))), 1)


if __name__ == "__main__":
    unittest.main()
