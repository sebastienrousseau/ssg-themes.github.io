#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Measure every indexable page of public/ and write the numbers as Lean.

The rules and the proof are in .github/lean/SeoProofs.lean; this file only
counts, so a page cannot pass by the measurer's opinion of it. A page is one
line of numbers, in the order of the fields of `Page`. Titles, descriptions
and addresses are written as the first 64 bits of their SHA-256: different
numbers prove different texts.

Usage: seo_facts.py <public> <output.lean>
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from itertools import pairwise
from pathlib import Path
from urllib.parse import urljoin

import index_policy
import schema_types
from seo_audit import ORIGIN, VAGUE, Page, audit

SOCIAL = ("og:title", "og:description", "og:image", "og:url", "og:type", "twitter:card", "twitter:title", "twitter:description", "twitter:image")
CHUNK = 40


def digest(text: str) -> int:
    return int.from_bytes(hashlib.sha256(text.strip().lower().encode()).digest()[:8], "big")


def kind(path: str) -> int:
    """2 a gallery page, 1 a demo's home page, 0 any other demo page."""
    if re.fullmatch(r"(fr/)?(themes/[^/]+/)?", path):
        return 2
    return 1 if re.fullmatch(r"[^/]+/(fr/)?", path) else 0


def skips(page: Page) -> int:
    levels = [level for level, _ in page.h]
    return sum(b > a + 1 for a, b in pairwise(levels))


def language_faults(url: str, page: Page, pages: dict[str, Page]) -> int:
    """Alternates that are absent, not reciprocal, or lead to a hidden page."""
    if not page.hreflang:
        return 0
    langs, targets = {lang for lang, _ in page.hreflang}, [t for _, t in page.hreflang]
    faults = ("x-default" not in langs) + (url not in targets)
    return faults + sum(t not in pages or url not in [back for _, back in pages[t].hreflang] for t in targets)


def broken_data(page: Page) -> int:
    """Blocks that do not parse, or break a schema.org or Google rule."""
    def bad(block: str) -> bool:
        try:
            data = json.loads(block)
            return "@context" not in data or bool(schema_types.faults(data))
        except (ValueError, TypeError):
            return True
    return sum(bad(block) for block in page.jsonld)


def weak_links(page: Page) -> int:
    """Links whose words or address tell a crawler nothing, or mislead it."""
    count = 0
    for href, text, _ in page.links:
        if href is None:
            continue
        vague = text.strip().lower().strip(".:→ ") in VAGUE
        count += vague or href.startswith(("http://", "javascript:")) or bool(re.match(r"/[^?#]*/index\.html(?:[#?]|$)", href))
    return count


def inbound(pages: dict[str, Page]) -> dict[str, int]:
    """How many other indexable pages link to each page."""
    found: dict[str, set[str]] = {url: set() for url in pages}
    for url, page in pages.items():
        for href, _, _ in page.links:
            target = urljoin(url, (href or "").split("#")[0].split("?")[0])
            if target != url and target in found:
                found[target].add(url)
    return {url: len(sources) for url, sources in found.items()}


def row(url: str, page: Page, pages: dict[str, Page], html: str, links: int) -> list[int]:
    title, description = "".join(page.titles[:1]), "".join(page.descs[:1])
    h1 = [text for level, text in page.h if level == 1]
    return [
        digest(url), digest(title), digest(description), kind(url[len(ORIGIN) + 1:]),
        len(page.titles), len(title), len(page.descs), len(description),
        len(h1), len("".join(h1[:1])), skips(page),
        len(page.canon), int(page.canon[:1] == [url]), int(page.meta.get("og:url") == url), int(bool(page.lang) and page.viewport),
        language_faults(url, page, pages),
        sum(bool(page.meta.get(name)) for name in SOCIAL), int(page.meta.get("og:description") == description),
        len(page.jsonld), broken_data(page),
        sum(not (i.get("width") and i.get("height")) or i.get("alt") is None for i in page.imgs),
        weak_links(page), links, index_policy.words(html)]


def listed(root: Path) -> set[str]:
    """Every page address a crawler reaches from robots.txt."""
    todo, seen, pages = re.findall(r"Sitemap:\s*(\S+)", (root / "robots.txt").read_text()), set(), set()
    while todo:
        name = todo.pop()
        file = root / name.removeprefix(ORIGIN + "/")
        if name in seen or not file.is_file():
            continue
        seen.add(name)
        for loc in re.findall(r"<loc>([^<]+)</loc>", file.read_text(encoding="utf-8")):
            (todo.append if loc.endswith(".xml") else pages.add)(loc)
    return pages


def lean(rows: list[list[int]], sitemap: list[int]) -> str:
    chunks = [rows[i:i + CHUNK] for i in range(0, len(rows), CHUNK)]
    out = ["-- Written by scripts/seo_facts.py from the built site. Do not edit.", "import SeoRules", "namespace Seo", ""]
    for number, chunk in enumerate(chunks):
        lines = ",\n  ".join("⟨" + ", ".join(map(str, r)) + "⟩" for r in chunk)
        out.append(f"def part{number} : List Page := [\n  {lines}]\n")
    out.append("def site : List Page :=\n  " + " ++ ".join(f"part{n}" for n in range(len(chunks))) + "\n")
    out.append(f"def sitemap : List Nat := [\n  {', '.join(map(str, sitemap))}]\n")
    return "\n".join([*out, "end Seo", ""])


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("usage: seo_facts.py <public> <output.lean>", file=sys.stderr)
        return 2
    root, output = Path(argv[1]), Path(argv[2])
    pages, _ = audit(root)
    links = inbound(pages)
    urls = sorted(pages, key=digest)
    rows = [row(url, pages[url], pages, (root / url[len(ORIGIN) + 1:] / "index.html").read_text(encoding="utf-8"), links[url]) for url in urls]
    output.write_text(lean(rows, sorted(map(digest, listed(root)))), encoding="utf-8")
    output.with_suffix(".lean.txt").write_text("".join(f"{digest(url)} {url}\n" for url in urls), encoding="utf-8")
    print(f"seo facts: {len(rows)} indexable pages measured, into {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
