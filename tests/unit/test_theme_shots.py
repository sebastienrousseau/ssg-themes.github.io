# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/theme_shots.py: colour names, palettes and records."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import theme_shots as ts


class Colours(unittest.TestCase):
    def test_families(self) -> None:
        for colour, family in (("#ffffff", "white"), ("#000000", "black"), ("#808080", "grey"), ("#1a37a3", "blue"),
                               ("#ff7a3d", "orange"), ("#0a7d3c", "green"), ("#8a1c16", "red"), ("#f6f1ea", "cream")):
            self.assertEqual(ts.family(colour), family, colour)

    def test_every_published_colour_has_a_family_in_the_wording(self) -> None:
        import gallery_data
        words = gallery_data.strings(ts.REPO)
        for slug, record in ts.load().items():
            self.assertTrue(3 <= len(record["colours"]) <= 5, slug)
            self.assertEqual(len(record["colours"]), len(set(record["colours"])), slug)
            for colour in record["colours"]:
                for language in ("en", "fr"):
                    self.assertIn(ts.family(colour), words[language]["families"])


class Records(unittest.TestCase):
    def test_the_repository_passes(self) -> None:
        self.assertEqual(ts.check(), [])

    def test_a_picture_is_named_by_its_hash_on_the_cdn(self) -> None:
        self.assertEqual(ts.url("blog", "screen", 800, "0123abcd"),
                         "https://cloudcdn.pro/static-site-generator/v1/themes/blog/screen-800.0123abcd.webp")


if __name__ == "__main__":
    unittest.main()
