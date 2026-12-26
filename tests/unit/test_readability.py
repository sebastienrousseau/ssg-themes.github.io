# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/readability.py and readability_html.py: what the
gate reads from a built page and the rules it applies.

Run with `make test` (python3 -m unittest discover -s tests/unit).
"""

from __future__ import annotations

import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import readability as rd
import readability_html as rh

FIXTURE = """<!doctype html><html lang="fr-FR"><head>
<meta name="robots" content="index, follow"><title>t</title></head><body>
<header><nav><a href="/">Accueil du site</a></nav></header>
<p>Texte hors du main.</p>
<main id="main">
 <p class="eyebrow">Sur mesure</p>
 <h1>Titre</h1>
 <p>Premier paragraphe. <a href="/x">Un lien</a> dans la phrase.</p>
 <pre><code>code qui ne compte pas</code></pre>
 <table><tr><td>cellule</td></tr></table>
 <span class="visually-hidden">caché</span>
 <div aria-hidden="true">décor</div>
 <form><label>Nom</label><button>Envoyer</button></form>
 <ul><li><a href="/a">Lien seul</a></li><li>Un point <strong>fort</strong>.</li></ul>
 <section><div>Un texte libre dans une division, assez long pour compter ici.</div><div>Court</div></section>
 <a class="card" href="/c"><h3>Carte</h3><p>Description de carte.</p></a>
 <footer>pied</footer>
</main>
<footer>Pied de page</footer></body></html>"""


def page(body: str, lang: str = "en", head: str = "") -> str:
    return f'<!doctype html><html lang="{lang}"><head>{head}</head><body><main id="main">{body}</main></body></html>'


def prose(n_sentences: int, sentence: str = "The team ships a small tool each week.") -> str:
    return " ".join([sentence] * n_sentences)


class Extraction(unittest.TestCase):
    def test_blocks_inside_main_only(self) -> None:
        doc = rh.read(FIXTURE)
        self.assertEqual(doc.lang, "fr")
        self.assertFalse(doc.noindex)
        self.assertEqual(doc.mains, 1)
        got = [(b.kind, b.text, b.link_only) for b in doc.blocks]
        self.assertEqual(got, [
            ("p", "Sur mesure", False),
            ("h1", "Titre", False),
            ("p", "Premier paragraphe. Un lien dans la phrase.", False),
            ("li", "Lien seul", True),
            ("li", "Un point fort.", False),
            ("text", "Un texte libre dans une division, assez long pour compter ici.", False),
            ("text", "Court", False),
            ("h3", "Carte", True),
            ("p", "Description de carte.", True),
        ])

    def test_implicitly_closed_paragraphs_and_items(self) -> None:
        doc = rh.read(page("<h1>T</h1><p>One<p>Two<ul><li>A<li>B</ul>"))
        self.assertEqual([(b.kind, b.text) for b in doc.blocks],
                         [("h1", "T"), ("p", "One"), ("p", "Two"), ("li", "A"), ("li", "B")])

    def test_inline_code_reads_as_one_term(self) -> None:
        # Dropping it would join "...first." and "ssg reads it." into one
        # sentence, since the second would start in lower case.
        doc = rh.read(page("<h1>T</h1><p>Run <code>make build</code> first. <code>ssg</code> reads it.</p>"))
        self.assertEqual(doc.blocks[1].text, "Run Code first. Code reads it.")
        self.assertEqual(len(rd.rt.sentences(doc.blocks[1].text, "en")), 2)

    def test_closed_details_are_folded(self) -> None:
        doc = rh.read(page("<h1>FAQ</h1><details><summary>Why?</summary><p>Because it is.</p></details>"
                           "<details open><summary>How?</summary><p>Like this one.</p></details>"))
        self.assertEqual([(b.kind, b.folded) for b in doc.blocks],
                         [("h1", False), ("summary", False), ("p", True), ("summary", False), ("p", False)])

    def test_noindex_and_missing_main(self) -> None:
        doc = rh.read('<html lang="en-GB"><head><meta name="robots" content="noindex"></head>'
                      "<body><h1>x</h1></body></html>")
        self.assertTrue(doc.noindex)
        self.assertEqual((doc.mains, doc.blocks, doc.lang), (0, [], "en"))

    def test_redirect_stub(self) -> None:
        self.assertTrue(rh.is_redirect('<meta http-equiv="refresh" content="0; url=/x/">'))
        self.assertTrue(rh.is_redirect("<meta http-equiv=refresh content='0;url=/x/'>"))
        self.assertFalse(rh.is_redirect(page("<h1>x</h1>")))


class Rules(unittest.TestCase):
    def rules(self, body: str, lang: str = "en") -> dict[str, str]:
        return rd.analyse(rh.read(page(body, lang)))["failures"]

    def test_plain_page_passes(self) -> None:
        body = ("<h1>Build a site</h1><p>This theme builds a fast site. You get pages, a blog and search.</p>"
                f"<h2>Pages</h2><p>{prose(4)}</p><h2>Blog</h2><p>{prose(4)}</p><p>{prose(4)}</p>")
        report = rd.analyse(rh.read(page(body)))
        self.assertGreaterEqual(report["words"], 80)
        self.assertEqual(report["failures"], {})
        self.assertTrue(report["prose"])

    def test_short_page_gets_structural_checks_only(self) -> None:
        report = rd.analyse(rh.read(page(
            "<h1>Sorry</h1><p>Notwithstanding considerable organisational reconfiguration, "
            "unprecedented infrastructural modernisation necessitated postponement.</p>")))
        self.assertFalse(report["prose"])
        self.assertNotIn("ease", report["failures"])
        self.assertEqual(report["failures"], {})

    def test_hard_prose_fails_ease(self) -> None:
        hard = ("Comprehensive organisational documentation facilitates considerably "
                "improved institutional interoperability. ")
        failures = self.rules(f"<h1>Docs</h1><p>Read this first.</p><p>{hard * 4}</p><p>{hard * 4}</p>"
                              f"<p>{hard * 3}</p>")
        self.assertIn("ease", failures)

    def test_long_sentence_and_paragraph(self) -> None:
        long = " ".join(["word"] * 26) + "."
        failures = self.rules(f"<h1>T</h1><p>Short lead here.</p><p>{prose(5)}</p><p>{long}</p>"
                              f"<p>{prose(3)}</p>")
        self.assertIn("long-sentence", failures)
        self.assertIn("long-paragraph", failures)

    def test_average_sentence_length(self) -> None:
        eighteen = " ".join(["go"] * 17) + " now."
        failures = self.rules(f"<h1>T</h1><p>{eighteen}</p><p>{eighteen} {eighteen}</p>"
                              f"<p>{eighteen} {eighteen}</p>")
        self.assertIn("avg-sentence", failures)

    def test_lead_must_follow_the_h1(self) -> None:
        failures = self.rules("<h1>T</h1><h2>Featured</h2><p>The lead is late.</p>")
        self.assertIn("lead", failures)
        failures = self.rules("<h1>T</h1><ul><li><a href='/'>Only links</a></li></ul>")
        self.assertIn("lead", failures)
        failures = self.rules(f"<h1>T</h1><p>{' '.join(['word'] * 51)}.</p>")
        self.assertIn("lead", failures)
        self.assertEqual(self.rules("<p>Eyebrow</p><h1>T</h1><p>Short and first.</p>"), {})
        # An answer folded inside a closed <details> is not an opening paragraph.
        failures = self.rules("<h1>FAQ</h1><details><summary>Why?</summary><p>Because it is.</p></details>")
        self.assertIn("lead", failures)

    def test_structure(self) -> None:
        failures = self.rules("<h1>One</h1><p>First lead here.</p><h1>Two</h1>")
        self.assertIn("structure", failures)
        report = rd.analyse(rh.read("<html lang='en'><body><h1>x</h1><p>No main here.</p></body></html>"))
        self.assertIn("structure", report["failures"])

    def test_openers_in_copy_and_headings(self) -> None:
        self.assertIn("opener", self.rules("<h1>Welcome to Acme</h1><p>Acme files tax.</p>"))
        self.assertIn("opener", self.rules(
            "<h1>Tax</h1><p>Bienvenue chez Acme. Nous déposons vos comptes.</p>", "fr"))

    def test_passive_share(self) -> None:
        passive = "The file was created by the team. "
        failures = self.rules(f"<h1>T</h1><p>The team writes code.</p><p>{passive * 4}</p>"
                              f"<p>{passive * 4}</p><p>{passive * 4}</p>")
        self.assertIn("passive", failures)

    def test_headings_per_length(self) -> None:
        failures = self.rules("<h1>T</h1><p>The lead says it.</p>" + f"<p>{prose(4)}</p>" * 10)
        self.assertIn("headings", failures)


class Walk(unittest.TestCase):
    def test_pages_by_theme(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            public = Path(tmp) / "public"
            files = {
                "index.html": page("<h1>Gallery</h1><p>All themes.</p>"),
                "fr/index.html": page("<h1>Galerie</h1><p>Tous les thèmes.</p>", "fr"),
                "404.html": page("<h1>Lost</h1><p>Not here.</p>"),
                "saas/index.html": page("<h1>S</h1><p>A SaaS theme.</p>"),
                "saas/fr/index.html": page("<h1>S</h1><p>Un thème.</p>", "fr"),
                "saas/old/index.html": '<meta http-equiv="refresh" content="0; url=/saas/">',
                "saas/404.html": page("<h1>Lost</h1><p>Not here.</p>"),
                "retired/index.html": page("<h1>R</h1><p>Retired.</p>"),
                "downloads/index.html": page("<h1>D</h1><p>Files.</p>"),
            }
            for rel, text in files.items():
                (public / rel).parent.mkdir(parents=True, exist_ok=True)
                (public / rel).write_text(text, encoding="utf-8")
            got = sorted((theme, path) for theme, path, _ in rd.walk(public, {"saas"}))
        self.assertEqual(got, [
            ("(gallery)", "/"), ("(gallery)", "/404.html"), ("(gallery)", "/fr/"),
            ("saas", "/saas/"), ("saas", "/saas/404.html"), ("saas", "/saas/fr/"),
        ])

    def test_failing_counts_ignore_pending_and_noindex(self) -> None:
        reports = [
            {"theme": "a", "path": "/a/", "noindex": False, "failures": {"ease": "x"}},
            {"theme": "b", "path": "/b/", "noindex": False, "failures": {"ease": "x"}},
            {"theme": "b", "path": "/b/404/", "noindex": True, "failures": {"lead": "x"}},
            {"theme": "c", "path": "/c/", "noindex": False, "failures": {}},
        ]
        self.assertEqual([r["path"] for r in rd.blocking(reports, frozenset({"a"}))], ["/b/"])


class Pending(unittest.TestCase):
    STARTED_WITH = frozenset({
        "(gallery)", "academic", "accounting", "advisor", "ai", "app", "audio", "banking",
        "blog", "cli", "club", "consulting", "dashboard", "data", "docs", "ecommerce",
        "font", "generator", "ide", "investment", "opensource", "payments", "planner",
        "platform", "portfolio", "product", "research", "saas", "science", "security",
        "specification",
    })

    def test_pending_set_only_shrinks(self) -> None:
        # Every theme started pending its rewrite; nothing may join the set,
        # it only empties as each theme's rewrite merges.
        self.assertLessEqual(rd.READABILITY_PENDING, self.STARTED_WITH)

    def test_browser_probe_holds_the_same_set(self) -> None:
        source = (ROOT / "tests" / "aaa" / "content-first.mjs").read_text(encoding="utf-8")
        match = re.search(r"CONTENT_PENDING = new Set\(\[(.*?)\]\)", source, re.DOTALL)
        self.assertIsNotNone(match, "content-first.mjs must declare CONTENT_PENDING")
        names = frozenset(re.findall(r"'([^']+)'", match.group(1)))
        self.assertEqual(names, rd.READABILITY_PENDING)


class GalleryPages(unittest.TestCase):
    def test_every_page_of_the_gallery_is_read_and_no_stub_is(self) -> None:
        import readability
        for url in ("/", "/fr/", "/404.html", "/fr/404.html", "/themes/blog/", "/fr/themes/blog/"):
            self.assertTrue(readability.GALLERY.fullmatch(url), url)
        for url in ("/almanac/", "/themes/", "/fr/almanac/", "/almanac/404.html"):
            self.assertFalse(readability.GALLERY.fullmatch(url), url)


if __name__ == "__main__":
    unittest.main()
