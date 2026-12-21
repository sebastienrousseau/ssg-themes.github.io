# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the third-party scan in scripts/pageweight.py.

Images and video load from cloudcdn.pro under the owner's media rule, so
they are not third-party subresources. A script, stylesheet or font from
the same host still is. Run with `make test`.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import pageweight


class ThirdPartySubresourceTests(unittest.TestCase):
    def test_cloudcdn_media_is_first_party(self) -> None:
        html = ('<img src="https://cloudcdn.pro/stocks/images/a-640.webp" alt="">'
                '<video><source src="https://cloudcdn.pro/stocks/videos/a-960.webm"></video>'
                '<link rel="preload" as="image" href="https://cloudcdn.pro/stocks/images/a-480.webp">')
        self.assertEqual(pageweight.third_party_subresources(html), [])

    def test_cloudcdn_script_is_third_party(self) -> None:
        html = '<script src="https://cloudcdn.pro/shared/app.js"></script>'
        self.assertEqual(pageweight.third_party_subresources(html),
                         ["https://cloudcdn.pro/shared/app.js"])

    def test_other_image_host_is_third_party(self) -> None:
        html = '<img src="https://images.example.net/a.webp" alt="">'
        self.assertEqual(pageweight.third_party_subresources(html),
                         ["https://images.example.net/a.webp"])


if __name__ == "__main__":
    unittest.main()
