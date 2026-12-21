# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the no-third-party scan's media-host rule in scripts/validate.py.

The owner's rule serves every image and video from cloudcdn.pro, so an
archetype may name it in a media URL. Any other use of the host (a script,
a stylesheet, a bare mention) still fails, as every other forbidden host
does. Run with `make test`.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import validate


class ForbiddenHostsTests(unittest.TestCase):
    def test_cloudcdn_media_urls_pass(self) -> None:
        text = ('<img src="https://cloudcdn.pro/stocks/images/a-640.webp" '
                'srcset="https://cloudcdn.pro/static-site-generator/v1/themes/blog/a-480.webp 480w">'
                '<source src="https://cloudcdn.pro/stocks/videos/road-960.mp4">'
                'url("https://cloudcdn.pro/stocks/images/fold-1200.webp")')
        self.assertEqual(validate.forbidden_hosts(text, frozenset()), [])

    def test_cloudcdn_script_fails(self) -> None:
        text = '<script src="https://cloudcdn.pro/shared/app.js"></script>'
        self.assertEqual(validate.forbidden_hosts(text, frozenset()), ["cloudcdn.pro"])

    def test_bare_cloudcdn_mention_fails(self) -> None:
        self.assertEqual(validate.forbidden_hosts("Hosted on cloudcdn.pro.", frozenset()),
                         ["cloudcdn.pro"])

    def test_templated_media_url_passes(self) -> None:
        text = ('<img src="https://cloudcdn.pro/static-site-generator/v1/themes/'
                'ecommerce/{{product_image}}-640.webp">')
        self.assertEqual(validate.forbidden_hosts(text, frozenset()), [])

    def test_csp_image_source_passes(self) -> None:
        text = ('<meta http-equiv="Content-Security-Policy" content="default-src '
                "'self'; img-src 'self' https://cloudcdn.pro data:; font-src 'self'\">")
        self.assertEqual(validate.forbidden_hosts(text, frozenset()), [])

    def test_csp_script_source_fails(self) -> None:
        text = "script-src 'self' https://cloudcdn.pro; img-src 'self'"
        self.assertEqual(validate.forbidden_hosts(text, frozenset()), ["cloudcdn.pro"])

    def test_other_hosts_still_fail(self) -> None:
        text = '<img src="https://cdn.jsdelivr.net/x.webp">'
        self.assertEqual(validate.forbidden_hosts(text, frozenset()), ["cdn.jsdelivr.net"])

    def test_allowed_origins_pass(self) -> None:
        text = '<script src="https://cloudcdn.pro/shared/app.js"></script>'
        self.assertEqual(validate.forbidden_hosts(text, frozenset({"cloudcdn.pro"})), [])


if __name__ == "__main__":
    unittest.main()
