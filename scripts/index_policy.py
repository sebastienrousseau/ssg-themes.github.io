#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Keep the demos' thin sample pages out of search results.

A demo has the pages a real site needs: a thank-you page, a cookie notice, a
tag with one post. They show the layout, but they answer nobody's search, and
search engines judge the whole host by such pages. A demo page with fewer
than THIN words in <main> therefore asks not to be indexed, together with its
translation, so that no language points at a hidden page. Links on it are
still followed, a demo's two home pages always stay, and `data-sample` tells
the readability gate to go on checking it.
"""
from __future__ import annotations

import re
from pathlib import Path

THIN = 150
MAIN = re.compile(r"<main\b.*?</main>", re.DOTALL)
HIDDEN = re.compile(r"<(script|style|svg)\b.*?</\1>|<[^>]+>", re.DOTALL)
CANONICAL = re.compile(r'<link rel="canonical" href="([^"]+)"')
ALTERNATE = re.compile(r'\s*<link\b[^>]*\bhreflang="[^"]*"[^>]*\bhref="([^"]*)"[^>]*/?>')
ROBOTS = re.compile(r'<meta name="robots" content="([^"]*)"[^>]*>')
SAMPLE = '<meta name="robots" content="noindex, follow" data-sample="thin" />'
HOMES = ("index.html", "fr/index.html")


def words(html: str) -> int:
    """Words a reader sees in <main>."""
    main = MAIN.search(html)
    return len(HIDDEN.sub(" ", main.group(0)).split()) if main else 0


def indexable(html: str) -> bool:
    robots = ROBOTS.search(html)
    return bool(CANONICAL.search(html)) and not (robots and "noindex" in robots.group(1).lower())


def thin(root: Path) -> list[Path]:
    """The thin pages of one built demo, with their translations."""
    pages = {p: p.read_text(encoding="utf-8") for p in sorted(root.rglob("*.html"))}
    pages = {p: html for p, html in pages.items() if indexable(html)}
    at = {CANONICAL.search(html).group(1): p for p, html in pages.items()}
    homes = {root / name for name in HOMES}
    found = {p for p, html in pages.items() if p not in homes and words(html) < THIN}
    for page in tuple(found):
        found |= {at[url] for url in ALTERNATE.findall(pages[page]) if url in at}
    return sorted(found - homes)


def hide(html: str) -> str:
    html = ALTERNATE.sub("", html)
    if ROBOTS.search(html):
        return ROBOTS.sub(SAMPLE, html, count=1)
    return html.replace("</head>", f"{SAMPLE}</head>", 1)


def apply(root: Path) -> int:
    pages = thin(root)
    for page in pages:
        page.write_text(hide(page.read_text(encoding="utf-8")), encoding="utf-8")
    return len(pages)
