# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Exercise the public sitemap checks against a miniature demo."""
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from theme_discovery import publish_sitemap


class ThemeDiscovery(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.home = "https://themes.example.org/demo/"
        self.sitemap = self.root / "sitemap.xml"
        self.metadata = {"title": {}, "description": {}}

    def write_page(self, relative="", canonical=None, noindex=False):
        directory = self.root / relative
        directory.mkdir(exist_ok=True)
        robots = '<meta name="robots" content="noindex, follow">' if noindex else ""
        (directory / "index.html").write_text(
            '<html lang="en"><head><title>Demo guide</title>'
            '<meta name="description" content="Read the demo guide.">'
            f'<link rel="canonical" href="{canonical or self.home + relative}">'
            f'{robots}</head></html>'
        )

    def write_sitemap(self, *urls):
        entries = "".join(f"<url><loc>{url}</loc><lastmod></lastmod></url>" for url in urls)
        self.sitemap.write_text(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            f"{entries}</urlset>"
        )

    def test_rebase_sample_and_remove_noindex(self):
        self.write_page()
        self.write_page("offline/", noindex=True)
        self.write_sitemap("https://example.com/", "https://example.com/offline/")
        self.assertEqual(publish_sitemap(self.sitemap, self.home, self.metadata), 1)
        xml = self.sitemap.read_text()
        self.assertIn(f"<loc>{self.home}</loc>", xml)
        self.assertNotIn("offline", xml)
        self.assertNotIn("example.com", xml)
        self.assertNotIn("lastmod", xml)

    def test_restore_missing_homepage_after_canonical_check(self):
        self.write_page()
        self.write_sitemap()
        self.assertEqual(publish_sitemap(self.sitemap, self.home, self.metadata), 1)
        self.assertIn(f"<loc>{self.home}</loc>", self.sitemap.read_text())

    def test_canonical_mismatch_fails(self):
        self.write_page(canonical="https://example.com/")
        self.write_sitemap(self.home)
        with self.assertRaisesRegex(ValueError, "canonical differs"):
            publish_sitemap(self.sitemap, self.home, self.metadata)

    def test_repeated_metadata_fails(self):
        self.write_page()
        self.write_page("help/")
        self.write_sitemap(self.home, self.home + "help/")
        with self.assertRaisesRegex(ValueError, "duplicate title"):
            publish_sitemap(self.sitemap, self.home, self.metadata)
