# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/gallery_pages.py and gallery_data.py, on every
real theme's copy and pictures, with a small stand-in for its demo."""
from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import gallery_cards
import gallery_data
import gallery_pages
import schema_types
import taxonomy
import theme_shots

REPO = taxonomy.REPO


def themes(demo: Path) -> list[gallery_data.Theme]:
    shots, copy, found = theme_shots.load(REPO), gallery_data.page_copy(REPO), []
    for folder in gallery_cards.themes(REPO):
        data = {**gallery_cards.manifest(folder), "elements": []}
        record = shots[folder.name]
        found.append(gallery_data.Theme(folder.name, data, record, ("faq",), 3, 9, demo, copy[folder.name]))
    return sorted(found, key=lambda t: t.name.casefold())


class Pages(unittest.TestCase):
    def setUp(self) -> None:
        self.themes = themes(Path("unused"))
        words, say = taxonomy.load(REPO), gallery_data.strings(REPO)
        self.galleries = [gallery_pages.Gallery(self.themes, words, say, language) for language in ("en", "fr")]

    def test_titles_and_descriptions_fit_and_are_unique(self) -> None:
        for gallery in self.galleries:
            titles = [t.say(gallery.locale)["title"] for t in self.themes]
            descriptions = [t.say(gallery.locale)["description"] for t in self.themes]
            self.assertEqual(len(set(titles)), len(titles))
            self.assertEqual(len(set(descriptions)), len(descriptions))
            for title, description in zip(titles, descriptions, strict=True):
                self.assertLessEqual(len(title), 60, title)
                self.assertTrue(110 <= len(description) <= 160, f"{len(description)}: {description}")

    def test_every_picture_has_its_own_caption(self) -> None:
        copy = gallery_data.page_copy(REPO)
        for folder in gallery_cards.themes(REPO):
            elements = gallery_cards.manifest(folder)["elements"]
            for locale in gallery_data.LOCALES:
                self.assertEqual(len(copy[folder.name][locale]["elements"]), len(elements), f"{folder.name} {locale}")
                self.assertEqual(len(copy[folder.name][locale]["points"]), 3, f"{folder.name} {locale}")

    def test_french_punctuation_does_not_start_a_line(self) -> None:
        shop = gallery_data.page_copy(REPO)["ecommerce"]["fr"]
        self.assertEqual(shop["points"][0][0], "Est-ce que ça rentre\u00a0?")

    def test_cards_are_a_to_z_and_the_chips_add_up(self) -> None:
        for gallery in self.galleries:
            markup = gallery.listing()
            names = re.findall(r'<a class="card-link"[^>]*>([^<]+)</a>', markup)
            self.assertEqual(names, sorted(names, key=str.casefold))
            self.assertEqual(len(names), len(self.themes))
            counts = [int(n) for n in re.findall(r'class="chip-count">(\d+)<', markup)]
            self.assertEqual(counts[0], sum(counts[1:]))

    def test_a_page_links_its_demo_downloads_and_neighbours(self) -> None:
        gallery, blog = self.galleries[1], next(t for t in self.themes if t.slug == "blog")
        meta, body = gallery.theme_page(blog)
        self.assertEqual(meta["page_path"], "themes/blog/")
        for link in ('href="/blog/fr/"', 'href="/downloads/blog.zip"', 'href="/fr/themes/banking/"', 'href="/fr/themes/cli/"'):
            self.assertIn(link, body)
        graph = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', body, re.DOTALL).group(1))
        self.assertEqual(graph["@graph"][0]["version"], blog.data["version"])
        self.assertEqual(schema_types.faults(graph), [])
        self.assertEqual(len(re.findall("<h1", body)), 1)

    def test_similar_themes_share_the_category_first(self) -> None:
        banking = next(t for t in self.themes if t.slug == "banking")
        near = gallery_data.similar(banking, self.themes)
        self.assertEqual([t.slug for t in near[:2]], ["investment", "payments"])
        self.assertNotIn(banking, near)


class ElementLinks(unittest.TestCase):
    def test_an_element_opens_the_same_place_in_each_language(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            demo = Path(tmp)
            (demo / "fr" / "tarifs").mkdir(parents=True)
            (demo / "prices").mkdir()
            (demo / "prices/index.html").write_text(
                '<head><link rel="alternate" hreflang="fr" href="https://x.org/shop/fr/tarifs/"></head>'
                '<h1 id="p">Prices</h1><h2 id="plans">Plans for all</h2>', encoding="utf-8")
            (demo / "fr/tarifs/index.html").write_text('<h1 id="t">Tarifs</h1><h2 id="offres">Offres</h2>', encoding="utf-8")
            shop = gallery_data.Theme("shop", {}, {}, (), 1, 1, demo, {})
            element = {"page": "prices", "heading": "Plans"}
            self.assertEqual(shop.element_url(element, "en"), "/shop/prices/#plans")
            self.assertEqual(shop.element_url(element, "fr"), "/shop/fr/tarifs/#offres")
            self.assertEqual(shop.element_url({"page": "prices"}, "fr"), "/shop/fr/tarifs/")
            with self.assertRaisesRegex(ValueError, "no heading"):
                shop.element_url({"page": "prices", "heading": "Gone"}, "en")


if __name__ == "__main__":
    unittest.main()
