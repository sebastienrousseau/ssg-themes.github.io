# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for the built-site media-origin check in scripts/cloudcdn_images.py.

Every image and video a built page or stylesheet loads must come from
cloudcdn.pro: never from the site's own origin, a relative path, or any
other host.
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import cloudcdn_images

CDN = "https://cloudcdn.pro/stocks/images/desk-640.webp"


def offences(files: dict[str, str]) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        public = Path(tmp)
        for name, text in files.items():
            path = public / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return [url for _, url in cloudcdn_images.off_cdn_media(public)]


class OffCdnMediaTests(unittest.TestCase):
    def test_relative_img_src_fails(self) -> None:
        self.assertEqual(offences({"a/index.html": '<img src="images/a.webp" alt="">'}),
                         ["images/a.webp"])

    def test_root_relative_srcset_candidate_fails(self) -> None:
        html = f'<img src="{CDN}" srcset="{CDN} 640w, /blog/images/a-960.webp 960w" alt="">'
        self.assertEqual(offences({"index.html": html}), ["/blog/images/a-960.webp"])

    def test_own_host_social_card_fails(self) -> None:
        html = ('<meta property="og:image" '
                'content="https://themes.static-site-generator.com/blog/images/screenshot.png">')
        self.assertEqual(offences({"index.html": html}),
                         ["https://themes.static-site-generator.com/blog/images/screenshot.png"])

    def test_other_host_fails(self) -> None:
        html = '<script type="application/ld+json">{"logo": "https://example.com/logo.png"}</script>'
        self.assertEqual(offences({"index.html": html}), ["https://example.com/logo.png"])

    def test_video_source_and_poster_fail(self) -> None:
        html = '<video poster="/club/poster.webp"><source src="/club/hero.mp4"></video>'
        self.assertEqual(sorted(offences({"index.html": html})),
                         ["/club/hero.mp4", "/club/poster.webp"])

    def test_favicon_link_fails(self) -> None:
        html = '<link rel="icon" href="/favicon.ico" sizes="any">'
        self.assertEqual(offences({"index.html": html}), ["/favicon.ico"])

    def test_stylesheet_url_fails(self) -> None:
        css = f'.a {{ background: url("images/fold-640.webp"); }} .b {{ background: url({CDN}); }}'
        self.assertEqual(offences({"a/styles.css": css}), ["images/fold-640.webp"])

    def test_inline_style_fails(self) -> None:
        html = "<div style=\"background-image: url('/hero.jpg')\"></div>"
        self.assertEqual(offences({"index.html": html}), ["/hero.jpg"])

    def test_cloudcdn_data_and_svg_pass(self) -> None:
        html = (f'<img src="{CDN}" alt=""><img src="data:image/png;base64,AAAA" alt="">'
                '<link rel="icon" href="/assets/marks/x-favicon.svg">'
                f'<video poster="{CDN}"><source src="https://cloudcdn.pro/stocks/videos/a-960.mp4"></video>')
        self.assertEqual(offences({"index.html": html}), [])

    def test_code_samples_and_links_pass(self) -> None:
        html = ('<pre><code>&lt;img src="/images/hero.png"&gt;</code></pre>'
                '<a href="/press/kit.png">Press kit</a>')
        self.assertEqual(offences({"index.html": html}), [])


if __name__ == "__main__":
    unittest.main()
