# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Regression checks for the sitemap every theme is given."""
import importlib.util
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

MODULE = Path(__file__).resolve().parents[2] / 'scripts/sitemap.py'
spec = importlib.util.spec_from_file_location('sitemap', MODULE)
sitemap = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sitemap)


class Sitemap(unittest.TestCase):
    def test_recovers_empty_sitemap_and_omits_unverified_dates(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'index.html').write_text('<link rel="canonical" href="https://example.com/">')
            for slug in ('archive', '404', 'private'):
                (root / slug).mkdir()
            (root / 'archive/index.html').write_text(
                '<link rel="canonical" href="https://example.com/archive/">')
            (root / '404/index.html').write_text(
                '<link rel="canonical" href="https://example.com/404/">')
            (root / 'private/index.html').write_text(
                '<meta name="robots" content="noindex, follow">'
                '<link rel="canonical" href="https://example.com/private/">')
            path = root / 'sitemap.xml'
            path.write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"/>')
            self.assertEqual(sitemap.build_sitemap(path), 2)
            root_xml = ET.parse(path).getroot()
            ns = {'s': sitemap.SITEMAP}
            self.assertEqual([e.text for e in root_xml.findall('s:url/s:loc', ns)],
                             ['https://example.com/', 'https://example.com/archive/'])
            self.assertEqual(root_xml.findall('s:url/s:lastmod', ns), [])
            self.assertEqual(sitemap.build_sitemap(path), 2)

    def test_leaves_out_alias_pages(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'index.html').write_text('<link rel="canonical" href="https://example.com/">')
            (root / 'old').mkdir()
            (root / 'old/index.html').write_text('<link rel="canonical" href="https://example.com/">')
            self.assertEqual(sitemap.build_sitemap(root / 'sitemap.xml'), 1)

    def test_rejects_canonical_outside_site(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'index.html').write_text('<link rel="canonical" href="https://example.com/">')
            (root / 'wrong.html').write_text('<link rel="canonical" href="https://other.example/">')
            with self.assertRaises(ValueError):
                sitemap.build_sitemap(root / 'sitemap.xml')


if __name__ == '__main__':
    unittest.main()
