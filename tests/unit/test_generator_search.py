# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/generator_search.py.

Run with `make test` (python3 -m unittest discover -s tests/unit).
"""

from __future__ import annotations

import base64
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import generator_search as gfr

JS = (
    "if(!hits.length){results.innerHTML='<div class=\"ssg-no-results\" role=\"status\">"
    "No results for \u201c&ldquo;\\'+esc(q)+\\'&rdquo;\u201d</div>';"
    "if(sr)sr.textContent='No results found';return}\n"
    "results.innerHTML=html;active=-1;if(sr)sr.textContent=hits.length+' result'+"
    "(hits.length===1?'':'s')+' found'}\n"
)
BUTTON = (
    '<button id="ssg-search-btn" type="button" aria-label="Search">\n<svg></svg>\n'
    "<span>Search</span>\n<kbd>K</kbd>\n</button>"
)
WIDGET = (
    "<!-- SSG Search Widget -->\n<div id=\"ssg-search-widget\">\n"
    '<div id="ssg-search-overlay" role="dialog" aria-label="Search">\n'
    '<input id="ssg-search-input" type="search" placeholder="Search documentation..." '
    'autocomplete="off" aria-label="Search"/>\n'
    '<div class="ssg-search-footer"><span><kbd>Esc</kbd> close</span>'
    "<span><kbd>&uarr;</kbd><kbd>&darr;</kbd> navigate</span>"
    "<span><kbd>Enter</kbd> open</span></div>\n"
    '<script src="/t/_csp/641e00f8d986dbcb.js" integrity="sha384-OLD" crossorigin="anonymous"></script>\n'
    "</div>"
)


def page(lang: str) -> str:
    return f'<!doctype html><html lang="{lang}"><body><nav>{BUTTON}</nav><main>x</main>{WIDGET}</body></html>'


class Localise(unittest.TestCase):
    def test_french_page_gets_french_labels(self) -> None:
        out = gfr.localise_markup(page("fr-FR"))
        for english in ('aria-label="Search"', "<span>Search</span>", "Search documentation",
                        " close</span>", " navigate</span>", " open</span>"):
            self.assertNotIn(english, out)
        for french in ('aria-label="Rechercher"', "<span>Rechercher</span>",
                       'placeholder="Rechercher sur le site…"', "<kbd>Échap</kbd> pour fermer",
                       "<kbd>Entrée</kbd> pour ouvrir"):
            self.assertIn(french, out)

    def test_button_without_dialog_is_localised(self) -> None:
        # Taxonomy listings carry the header button but no dialog or script.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "fr").mkdir()
            (root / "fr" / "index.html").write_text(f'<html lang="fr"><body><nav>{BUTTON}</nav></body></html>')
            self.assertEqual(gfr.run(root), 1)
            self.assertIn("<span>Rechercher</span>", (root / "fr" / "index.html").read_text())

    def test_markup_outside_the_widget_is_untouched(self) -> None:
        html = page("fr-FR").replace("<main>x</main>", '<main><a aria-label="Search">Search</a></main>')
        self.assertIn('<main><a aria-label="Search">Search</a></main>', gfr.localise_markup(html))

    def test_french_script(self) -> None:
        out = gfr.localise_script(JS)
        self.assertNotIn("No results", out)
        self.assertNotIn("' found'", out)
        self.assertIn("Aucun résultat pour «\u00a0", out)
        self.assertIn("'Aucun résultat'", out)
        self.assertIn("résultat", out)

    def test_unknown_script_is_left_alone(self) -> None:
        self.assertIsNone(gfr.localise_script("var x=1;"))


class Run(unittest.TestCase):
    def test_each_language_gets_its_own_repinned_copy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "t" / "_csp").mkdir(parents=True)
            (root / "t" / "_csp" / "641e00f8d986dbcb.js").write_text(JS)
            (root / "t" / "index.html").write_text(page("en-GB"))
            (root / "t" / "fr").mkdir()
            (root / "t" / "fr" / "index.html").write_text(page("fr-FR"))
            self.assertEqual(gfr.run(root), 2)
            en = (root / "t" / "index.html").read_text()
            fr = (root / "t" / "fr" / "index.html").read_text()
            self.assertIn("<span>Search</span>", en)
            self.assertIn("<span>Rechercher</span>", fr)
            scripts = {p.name: p.read_bytes() for p in (root / "t" / "_csp").glob("*.js")}
            self.assertEqual(len(scripts), 3)
            for html, marker in ((en, b"No results for \xe2\x80\x9c'+esc(q)"), (fr, b"Aucun")):
                self.assertNotIn("641e00f8d986dbcb", html)
                name, data = next((n, d) for n, d in scripts.items() if f"_csp/{n}" in html)
                self.assertIn(marker, data)
                want = "sha384-" + base64.b64encode(hashlib.sha384(data).digest()).decode()
                self.assertIn(f'src="/t/_csp/{name}" integrity="{want}"', html)
            self.assertEqual(gfr.run(root), 0)

    def test_english_copy_only_fixes_the_quoting(self) -> None:
        out = gfr.localise_script(JS, "en")
        self.assertIn("No results for \u201c'+esc(q)+'\u201d</div>'", out)
        self.assertIn("'No results found'", out)

if __name__ == "__main__":
    unittest.main()
