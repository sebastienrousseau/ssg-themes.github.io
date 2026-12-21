# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/cdn_previews.py.

The gallery's previews (social cards, screenshots, card rungs) and its
favicon are served from cloudcdn.pro under content-hashed names, so a new
screenshot gets a new URL instead of overwriting an immutable one.
"""

from __future__ import annotations

import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import cdn_previews

BASE = "https://cloudcdn.pro/static-site-generator/v1"


def repo_with(tmp: str) -> tuple[Path, str, str]:
    root = Path(tmp)
    (root / "themes" / "blog" / "images").mkdir(parents=True)
    (root / "themes" / "blog" / "images" / "screenshot.png").write_bytes(b"png")
    (root / "themes" / "blog" / "images" / "card.webp").write_bytes(b"card")
    (root / "showcase" / "images").mkdir(parents=True)
    (root / "showcase" / "images" / "screenshot.png").write_bytes(b"gallery")
    (root / "favicon.ico").write_bytes(b"ico")
    blog = hashlib.sha256(b"png").hexdigest()[:8]
    card = hashlib.sha256(b"card").hexdigest()[:8]
    return root, blog, card


class PreviewUrlTests(unittest.TestCase):
    def test_theme_preview_gets_hashed_cdn_name(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root, blog, _ = repo_with(tmp)
            self.assertEqual(cdn_previews.cdn_path(root, "blog", "screenshot.png"),
                             f"static-site-generator/v1/themes/blog/screenshot.{blog}.png")

    def test_missing_preview_has_no_url(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root, _, _ = repo_with(tmp)
            self.assertIsNone(cdn_previews.cdn_path(root, "docs", "screenshot.png"))


class RewriteTests(unittest.TestCase):
    def rewrite(self, text: str) -> str:
        with tempfile.TemporaryDirectory() as tmp:
            root, self.blog, self.card = repo_with(tmp)
            self.gallery = hashlib.sha256(b"gallery").hexdigest()[:8]
            self.ico = hashlib.sha256(b"ico").hexdigest()[:8]
            return cdn_previews.rewrite(text, root)

    def test_social_card_on_own_host(self) -> None:
        out = self.rewrite('<meta property="og:image" '
                           'content="https://themes.static-site-generator.com/blog/images/screenshot.png">')
        self.assertIn(f'content="{BASE}/themes/blog/screenshot.{self.blog}.png"', out)

    def test_gallery_social_card(self) -> None:
        out = self.rewrite('content="https://themes.static-site-generator.com/images/screenshot.png"')
        self.assertEqual(out, f'content="{BASE}/gallery/screenshot.{self.gallery}.png"')

    def test_relative_card_in_srcset(self) -> None:
        out = self.rewrite('srcset="../blog/images/card.webp 640w"')
        self.assertEqual(out, f'srcset="{BASE}/themes/blog/card.{self.card}.webp 640w"')

    def test_favicon(self) -> None:
        out = self.rewrite('<link rel="icon" href="/club/favicon.ico" sizes="32x32">')
        self.assertEqual(out, f'<link rel="icon" href="{BASE}/gallery/favicon.{self.ico}.ico" sizes="32x32">')

    def test_unknown_preview_is_left_for_the_check(self) -> None:
        text = 'content="https://example.com/docs/images/screenshot.png"'
        self.assertEqual(self.rewrite(text), text)

    def test_photographs_are_untouched(self) -> None:
        text = '<img src="/blog/images/city-640.webp" alt="">'
        self.assertEqual(self.rewrite(text), text)


class ExportTests(unittest.TestCase):
    def test_export_copies_every_preview_once(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root, blog, _ = repo_with(tmp)
            cdn = Path(tmp) / "cdn"
            written = cdn_previews.export(root, cdn)
            self.assertEqual(len(written), 4)
            target = cdn / "clients" / f"static-site-generator/v1/themes/blog/screenshot.{blog}.png"
            self.assertEqual(target.read_bytes(), b"png")
            self.assertEqual(cdn_previews.export(root, cdn), [])


if __name__ == "__main__":
    unittest.main()
