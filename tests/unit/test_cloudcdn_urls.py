# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the CloudCDN URL check in scripts/cloudcdn_images.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import cloudcdn_images


def theme_with(tmp: str, body: str) -> tuple[Path, Path]:
    root = Path(tmp)
    cdn = root / "cdn"
    (cdn / "stocks" / "images").mkdir(parents=True)
    (cdn / "stocks" / "images" / "desk-640.webp").write_bytes(b"x")
    (cdn / "clients" / "static-site-generator" / "v1").mkdir(parents=True)
    (cdn / "clients" / "static-site-generator" / "v1" / "hero.webp").write_bytes(b"y")
    theme = root / "themes" / "spec"
    (theme / "content").mkdir(parents=True)
    (theme / "content" / "index.md").write_text(body, encoding="utf-8")
    return theme, cdn


class CloudcdnUrlTests(unittest.TestCase):
    def test_stock_url_resolves(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            theme, cdn = theme_with(tmp, '<img src="https://cloudcdn.pro/stocks/images/desk-640.webp">')
            found, missing = cloudcdn_images.cdn_url_rasters(theme, cdn)
            self.assertEqual(found, {"stocks/images/desk-640.webp"})
            self.assertEqual(missing, set())

    def test_client_url_resolves_under_clients(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            theme, cdn = theme_with(tmp, "banner: https://cloudcdn.pro/static-site-generator/v1/hero.webp")
            found, missing = cloudcdn_images.cdn_url_rasters(theme, cdn)
            self.assertEqual(found, {"static-site-generator/v1/hero.webp"})
            self.assertEqual(missing, set())

    def test_missing_url_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            theme, cdn = theme_with(tmp, "https://cloudcdn.pro/stocks/images/gone-1200.webp 1200w")
            found, missing = cloudcdn_images.cdn_url_rasters(theme, cdn)
            self.assertEqual(found, set())
            self.assertEqual(missing, {"stocks/images/gone-1200.webp"})

    def test_svg_and_pages_are_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            theme, cdn = theme_with(tmp, "https://cloudcdn.pro/beonux-icons/v1/flags/fr.svg https://cloudcdn.pro/")
            self.assertEqual(cloudcdn_images.cdn_url_rasters(theme, cdn), (set(), set()))


if __name__ == "__main__":
    unittest.main()
