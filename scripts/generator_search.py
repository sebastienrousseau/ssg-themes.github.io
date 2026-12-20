#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The generator's search widget: French on French pages, and working.

ssg injects its search button and dialog into every page with English
labels ("Search", "Search documentation...", "Esc close") and English
result messages in its script, whatever the page's language. Every French
page of every theme therefore carried an English search control. This
rewrites the widget's fixed strings on pages whose <html lang> is French,
and points them at a French copy of the widget script (a new
content-derived name in the same `_csp/` folder, with its own integrity);
English pages keep the original. The French no-results message also
fixes the generator's quoting, which printed `'+esc(q)+'` literally; the
English pages get a copy with only that fix.

Idempotent. The upstream fix, localised widget strings, belongs in ssg.

Usage: generator_search.py [public]
"""
from __future__ import annotations

import base64
import hashlib
import re
import sys
from pathlib import Path

NBSP = "\u00a0"
MARKER = "<!-- SSG Search Widget -->"
FRENCH_RE = re.compile(r'<html\b[^>]*\blang="fr', re.IGNORECASE)
BUTTON_RE = re.compile(r'<button id="ssg-search-btn".*?</button>', re.DOTALL)
SCRIPT_RE = re.compile(r'<script src="([^"]*/_csp/[0-9a-f]+\.js)" integrity="[^"]*"')
BUTTON_TEXT = (
    ('aria-label="Search"', 'aria-label="Rechercher"'),
    ("<span>Search</span>", "<span>Rechercher</span>"),
)
WIDGET_TEXT = (
    ('role="dialog" aria-label="Search"', 'role="dialog" aria-label="Recherche"'),
    ('placeholder="Search documentation..."', 'placeholder="Rechercher sur le site…"'),
    ('aria-label="Search"/>', 'aria-label="Rechercher"/>'),
    ("<kbd>Esc</kbd> close", "<kbd>Échap</kbd> pour fermer"),
    ("</kbd> navigate", "</kbd> pour naviguer"),
    ("<kbd>Enter</kbd> open", "<kbd>Entrée</kbd> pour ouvrir"),
)
NO_RESULTS_RE = re.compile(r"No results for [^<]*?esc\(q\)[^<]*?</div>'")
SCRIPT_TEXT = {
    "fr": (
        (NO_RESULTS_RE, f"Aucun résultat pour «{NBSP}'+esc(q)+'{NBSP}»</div>'"),
        (re.compile(re.escape("'No results found'")), "'Aucun résultat'"),
        (re.compile(re.escape("hits.length+' result'+(hits.length===1?'':'s')+' found'")),
         "hits.length+(hits.length===1?' résultat trouvé':' résultats trouvés')"),
    ),
    "en": ((NO_RESULTS_RE, "No results for \u201c'+esc(q)+'\u201d</div>'"),),
}


def swap(text: str, pairs) -> str:
    for old, new in pairs:
        text = text.replace(old, new)
    return text


def localise_markup(html: str) -> str:
    """The widget's button and dialog with French labels."""
    html = BUTTON_RE.sub(lambda m: swap(m.group(0), BUTTON_TEXT), html, count=1)
    head, marker, widget = html.partition(MARKER)
    return head + marker + swap(widget, WIDGET_TEXT) if marker else html


def localise_script(js: str, lang: str = "fr") -> str | None:
    """The widget script in `lang` with its quoting fixed, or None if it is
    not the generator's (or is already done)."""
    for pattern, text in SCRIPT_TEXT[lang]:
        if not pattern.search(js):
            return None
        js = pattern.sub(lambda _m, t=text: t, js)
    return js


def sri(data: bytes) -> str:
    return "sha384-" + base64.b64encode(hashlib.sha384(data).digest()).decode("ascii")


def script_copy(public: Path, page: Path, url: str, lang: str, made: dict) -> tuple[str, str] | None:
    """(new URL, integrity) of the `lang` copy of the script at `url`."""
    source = public / url.lstrip("/") if url.startswith("/") else page.parent / url
    key = (source, lang)
    if key not in made:
        made[key] = None
        text = localise_script(source.read_text(encoding="utf-8"), lang) if source.is_file() else None
        if text is not None:
            data = text.encode("utf-8")
            target = source.with_name(hashlib.sha256(data).hexdigest()[:16] + ".js")
            target.write_bytes(data)
            made[key] = (target.name, sri(data))
    if made[key] is None:
        return None
    name, integrity = made[key]
    return url.rsplit("/", 1)[0] + "/" + name, integrity


def localise_page(public: Path, page: Path, made: dict) -> bool:
    html = page.read_text(encoding="utf-8")
    if MARKER not in html and 'id="ssg-search-btn"' not in html:
        return False
    lang = "fr" if FRENCH_RE.search(html) else "en"
    updated = localise_markup(html) if lang == "fr" else html
    # Taxonomy listings carry the button without the dialog or its script.
    match = SCRIPT_RE.search(updated, updated.find(MARKER)) if MARKER in updated else None
    copy = match and script_copy(public, page, match.group(1), lang, made)
    if copy:
        url, integrity = copy
        updated = updated[:match.start()] + f'<script src="{url}" integrity="{integrity}"' + updated[match.end():]
    if updated == html:
        return False
    page.write_text(updated, encoding="utf-8")
    return True


def run(public: Path) -> int:
    """Localise every page under `public`; returns pages changed."""
    made: dict = {}
    return sum(localise_page(public, page, made) for page in sorted(public.rglob("*.html")))


def main(argv: list[str]) -> int:
    public = Path(argv[1] if len(argv) > 1 else "public")
    if not public.is_dir():
        print(f"generator_search: {public} is not a directory", file=sys.stderr)
        return 1
    print(f"generator search: widget fixed on {run(public)} page(s), in French on French ones")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
