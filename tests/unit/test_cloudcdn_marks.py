# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the theme-mark check in scripts/cloudcdn_images.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import cloudcdn_images

SYMBOLIC = (
    b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" '
    b'stroke="currentColor"><title>Blog</title><path d="M4 4h16"/></svg>\n'
)
INLINE = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" stroke="currentColor"><path d="M4 4h16"/></svg>'
FAVICON = b'<svg xmlns="http://www.w3.org/2000/svg"><title>Blog</title></svg>\n'
HEAD = b'<link rel="icon" type="image/svg+xml" href="assets/marks/blog-favicon.svg" />'


def tree(tmp: str, *, favicon: bytes = FAVICON, head: bytes = HEAD,
         header: bytes = b'<a class="brand"><span class="theme-mark">' + INLINE + b"</span></a>"
         ) -> tuple[Path, Path]:
    root = Path(tmp)
    cdn = root / "cdn" / "clients" / "beonux-icons" / "v1" / "ssg-themes"
    cdn.mkdir(parents=True)
    (cdn / "blog-favicon.svg").write_bytes(FAVICON)
    (cdn / "blog-symbolic.svg").write_bytes(SYMBOLIC)
    theme = root / "themes" / "blog"
    (theme / "assets" / "marks").mkdir(parents=True)
    (theme / "assets" / "marks" / "blog-favicon.svg").write_bytes(favicon)
    (theme / "assets" / "marks" / "blog-symbolic.svg").write_bytes(SYMBOLIC)
    (theme / "_layouts").mkdir()
    (theme / "_layouts" / "base.html").write_bytes(head)
    (theme / "_layouts" / "header.html").write_bytes(header)
    return root / "themes", root / "cdn"


class ThemeMarks(unittest.TestCase):
    def test_wired_theme_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(cloudcdn_images.check_marks(*tree(tmp), frozenset()), [])

    def test_inline_mark_drops_only_the_title(self) -> None:
        self.assertEqual(cloudcdn_images.inline_mark(SYMBOLIC), INLINE)

    def test_edited_copy_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            errors = cloudcdn_images.check_marks(
                *tree(tmp, favicon=FAVICON.replace(b"Blog", b"Log")), frozenset())
            self.assertTrue(any("does not match a CloudCDN master" in e for e in errors))

    def test_unlinked_favicon_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            errors = cloudcdn_images.check_marks(
                *tree(tmp, head=b'<link rel="icon" href="favicon.ico" />'), frozenset())
            self.assertEqual(errors, ["blog: no layout links blog-favicon.svg as the favicon"])

    def test_monogram_header_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            errors = cloudcdn_images.check_marks(
                *tree(tmp, header=b'<span class="brand-mark">B</span>'), frozenset())
            self.assertEqual(
                errors, ["blog: no layout inlines blog-symbolic.svg as the header mark"])

    def test_missing_marks_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            themes, cdn = tree(tmp)
            (themes / "cli" / "_layouts").mkdir(parents=True)
            errors = cloudcdn_images.check_marks(themes, cdn, frozenset())
            self.assertEqual(len(errors), 1)
            self.assertIn("cli: missing", errors[0])
            self.assertEqual(cloudcdn_images.check_marks(themes, cdn, frozenset({"cli"})), [])

    def test_wired_pending_theme_must_leave_the_list(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            errors = cloudcdn_images.check_marks(*tree(tmp), frozenset({"blog"}))
            self.assertEqual(errors, ["blog: wired, remove it from MARKS_PENDING"])


if __name__ == "__main__":
    unittest.main()
