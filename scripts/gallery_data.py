#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Everything the gallery says about a theme, gathered in one place.

Copy comes from its theme.json, tags from its built demo (taxonomy.py),
pictures and colours from showcase/shots.json (theme_shots.py). Nothing
about a theme is typed into a gallery page.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from functools import cached_property
from html import unescape
from pathlib import Path

import anchor_headings
import gallery_cards
import taxonomy
import theme_shots

LOCALES = ("en", "fr")
FRENCH = re.compile(r'<link\b(?=[^>]*\bhreflang="?fr)[^>]*\bhref="?([^"\s>]+)')
MENU = re.compile(r'<a\b(?=[^>]*\bdata-lang="?fr)[^>]*\bhref="?([^"\s>]+)')
HEADING = re.compile(r"<h([1-3])([^>]*)>(.*?)</h\1>", re.DOTALL)
IDENTIFIER = re.compile(r'\bid="?([^"\s>]+)')
MARKUP = re.compile(r"<[^>]+>")


def headings(html: str) -> list[tuple[str, str]]:
    """(id, text) of each heading, with the ids the build is about to add."""
    found = []
    for match in HEADING.finditer(anchor_headings.add_ids(html)[0]):
        identifier = IDENTIFIER.search(match.group(2))
        text = " ".join(unescape(MARKUP.sub("", match.group(3))).split())
        found.append((identifier.group(1) if identifier else "", text))
    return found


@dataclass(frozen=True)
class Theme:
    slug: str
    data: dict
    shots: dict
    tags: tuple[str, ...]
    layouts: int
    pages: int
    demo: Path
    words: dict

    @property
    def name(self) -> str:
        return gallery_cards.brand(Path(self.slug), self.data)

    @property
    def category(self) -> str:
        return self.data["category"]

    @cached_property
    def colours(self) -> tuple[str, ...]:
        """The colour names it can be found by, each once."""
        return tuple(dict.fromkeys(theme_shots.family(c) for c in self.shots["colours"]))

    def copy(self, key: str, locale: str) -> str:
        return self.data[f"{key}_fr" if locale == "fr" else key]

    def say(self, locale: str) -> dict:
        """Its page's own copy: title, description, headline, points, captions."""
        return self.words[locale]

    def picture(self, name: str) -> tuple[str, str, int, int]:
        """src, srcset, width and height of one picture."""
        rungs, (_, ratio) = self.shots["pictures"][name], theme_shots.RUNGS[theme_shots.kind(name)]
        urls = {int(w): theme_shots.url(self.slug, name, w, digest) for w, digest in rungs.items()}
        widest = max(urls)
        return urls[min(urls)], ", ".join(f"{urls[w]} {w}w" for w in sorted(urls)), widest, round(widest * ratio)

    def element_url(self, element: dict, locale: str) -> str:
        """The element's place in the demo, in the reader's language. The two
        languages are built from one layout, so a heading keeps its position."""
        page = f"{element['page']}/" if element["page"] else ""
        html = (self.demo / page / "index.html").read_text(encoding="utf-8")
        place = self.position(element, html)
        path = f"/{self.slug}/{page}"
        if locale == "fr":
            # A page kept out of search names no alternate; its menu still does.
            link = (FRENCH.search(html) or MENU.search(html)).group(1)
            path = "/" + link.split("//", 1)[-1].split("/", 1)[1]
            french = self.demo / path.removeprefix(f"/{self.slug}/") / "index.html"
            html = french.read_text(encoding="utf-8")
        if place is None:
            return path
        listed = headings(html)
        anchor = listed[place][0] if place < len(listed) else ""
        return f"{path}#{anchor}" if anchor else path

    def position(self, element: dict, html: str) -> int | None:
        wanted = element.get("heading")
        if not wanted:
            return None
        for place, (_, text) in enumerate(headings(html)):
            if text.startswith(wanted):
                return place
        raise ValueError(f"{self.slug}: no heading on /{element['page']} starts with {wanted!r}")


def load(root: Path, public: Path) -> list[Theme]:
    """Every theme, A to Z by the name a reader sees."""
    words, shots, pages, found = taxonomy.load(root), theme_shots.load(root), page_copy(root), []
    for folder in gallery_cards.themes(root):
        demo, data = public / folder.name, gallery_cards.manifest(folder)
        found.append(Theme(folder.name, data, shots[folder.name], tuple(taxonomy.tags(demo, words)),
                           gallery_cards.layout_count(folder), len(taxonomy.demo_pages(demo)), demo, pages[folder.name]))
    return sorted(found, key=lambda theme: theme.name.casefold())


def page_copy(root: Path) -> dict:
    """The words written for each theme's page, by theme and language."""
    found: dict = {}
    for file in sorted((root / "showcase" / "copy").glob("*.json")):
        found |= json.loads(file.read_text(encoding="utf-8"), object_hook=typeset)
    return found


def typeset(node: dict) -> dict:
    """French sets a no-break space before : ; ? and !"""
    if "fr" in node:
        node["fr"] = json.loads(re.sub(r" ([:;?!])", "\u00a0\\1", json.dumps(node["fr"], ensure_ascii=False)))
    return node


def similar(theme: Theme, others: list[Theme], count: int = 3) -> list[Theme]:
    """The nearest themes: the same category first, then the most shared tags."""
    def nearness(other: Theme) -> tuple:
        shared = set(theme.tags) & set(other.tags)
        overlap = len(shared) / (len(set(theme.tags) | set(other.tags)) or 1)
        return (other.category != theme.category, -overlap, other.name.casefold())
    return sorted((o for o in others if o.slug != theme.slug), key=nearness)[:count]


def strings(root: Path) -> dict:
    return json.loads((root / "showcase" / "strings.json").read_text(encoding="utf-8"))
