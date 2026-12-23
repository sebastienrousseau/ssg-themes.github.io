# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/rebase_links.py.

Run with `make test` (python3 -m unittest discover -s tests/unit).
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import rebase_links

PREFIX = "/academic/"


class RebaseValue(unittest.TestCase):
    def test_root_absolute_gains_prefix(self) -> None:
        self.assertEqual(rebase_links.rebase_value("/about/", PREFIX), "/academic/about/")

    def test_index_html_links_canonicalise_to_directory(self) -> None:
        self.assertEqual(rebase_links.rebase_value("/index.html", PREFIX), "/academic/")
        self.assertEqual(rebase_links.rebase_value("/topics/index.html", PREFIX), "/academic/topics/")
        self.assertEqual(
            rebase_links.rebase_value("/academic/contact/index.html#form", PREFIX),
            "/academic/contact/#form",
        )

    def test_already_prefixed_is_idempotent(self) -> None:
        value = "/academic/_csp/a.js"
        self.assertEqual(rebase_links.rebase_value(value, PREFIX), value)

    def test_protocol_relative_and_absolute_untouched(self) -> None:
        for value in ("//cdn.example/x.js", "https://example.com/x", "#top", "page.html"):
            self.assertEqual(rebase_links.rebase_value(value, PREFIX), value)


class RebaseMarkup(unittest.TestCase):
    def test_srcset_candidates_keep_descriptors(self) -> None:
        html = '<img src="/a.webp" srcset="/a.webp 1x, /a@2x.webp 2x">'
        self.assertEqual(
            rebase_links.rebase_markup(html, PREFIX),
            '<img src="/academic/a.webp" '
            'srcset="/academic/a.webp 1x, /academic/a@2x.webp 2x">',
        )

    def test_preload_imagesrcset_is_rebased(self) -> None:
        # Regression: imagesrcset was missing from ATTRS, so the hero
        # preload candidates pointed at /_csp/ on the gallery root (404).
        html = (
            '<link rel="preload" as="image" href="/_csp/hero-192.webp" '
            'imagesrcset="/_csp/hero-192.webp 192w, /_csp/hero-288.webp 288w" imagesizes="96px">'
        )
        out = rebase_links.rebase_markup(html, PREFIX)
        self.assertIn(
            'imagesrcset="/academic/_csp/hero-192.webp 192w, '
            '/academic/_csp/hero-288.webp 288w"',
            out,
        )
        self.assertIn('href="/academic/_csp/hero-192.webp"', out)

    def test_script_and_style_bodies_are_verbatim(self) -> None:
        html = '<script src="/m.js">fetch("/api/")</script><style>a{b:url(/x.png)}</style>'
        out = rebase_links.rebase_markup(html, PREFIX)
        self.assertIn('src="/academic/m.js"', out)
        self.assertIn('fetch("/api/")', out)
        self.assertIn("url(/x.png)", out)

    def test_cloudcdn_favicon_is_served_locally(self) -> None:
        html = '<link rel="icon" href="https://cloudcdn.pro/example/favicon.ico" />'
        out = rebase_links.rebase_markup(html, PREFIX)
        self.assertIn('href="/academic/favicon.ico"', out)
        self.assertNotIn("cloudcdn.pro", out)


class DeferThemeInit(unittest.TestCase):
    INIT = '<script src="/t/theme-init.abc.js" integrity="sha384-X"></script>'

    def page(self, html_attrs: str) -> str:
        return (
            f"<!DOCTYPE html><html{html_attrs}><head><title>t</title>{self.INIT}"
            '<link rel="stylesheet" href="/t/s.css"></head><body></body></html>'
        )

    def test_theme_init_is_deferred_to_the_end_of_head(self) -> None:
        out = rebase_links._defer_theme_init(self.page(' lang="en"'))
        self.assertIn(
            '<script defer src="/t/theme-init.abc.js" integrity="sha384-X"></script></head>', out
        )

    def test_no_js_page_keeps_theme_init_blocking(self) -> None:
        # A layout that styles `html.no-js` needs the class gone before the
        # first paint; deferred, its no-script layout paints first and then
        # shifts (Lighthouse CLS 0.40 on audio's home page).
        page = self.page(' lang="en" class="no-js"')
        self.assertEqual(rebase_links._defer_theme_init(page), page)


if __name__ == "__main__":
    unittest.main()
