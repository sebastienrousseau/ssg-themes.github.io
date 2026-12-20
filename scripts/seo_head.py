#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Make a built theme's head agree with its canonical URLs.

ssg 0.0.77 leaves four search-engine faults in every built theme. Each is
a generator bug, so this pass is a stopgap until the generator fixes it:

1. `hreflang` alternates (in pages and the per-locale sitemaps) name
   `/about/index.html` while the canonical URL is `/about/`. Google,
   Bing and Ahrefs treat an alternate that is not canonical as an error,
   and the page then has no self-reference either.
2. `og:description` and `twitter:description` fall back to the first 160
   characters of body text, cut mid-word, when the generator cannot find
   the page's front matter. The page's own meta description is the text
   the author wrote for exactly this, so it wins.
3. `og:url` keeps the theme's sample origin (`https://example.com/...`)
   on site-tier themes. It must equal the canonical URL.
4. A theme's home pages are typed `og:type=article`; a home page is a
   `website`.

It also deletes the `robots.txt`, `sitemap.xml`, `news-sitemap.xml`,
`rss.xml` and `manifest.json` the generator writes into every page's
folder. Nothing links to them, crawlers read robots.txt only at the
host root, and their URLs are malformed (`/fr//about/index.html`).
A file is kept if any page or XML file in the theme names its path.
"""
import html
import re
import sys
from pathlib import Path

STRAY = ("robots.txt", "sitemap.xml", "news-sitemap.xml", "rss.xml", "manifest.json")
ALTERNATE = re.compile(r'(<(?:link|xhtml:link)\b[^>]*\bhreflang="[^"]*"[^>]*\bhref=")([^"]*?)index\.html(")')
CANONICAL = re.compile(r'<link rel="canonical" href="([^"]+)"')
DESCRIPTION = re.compile(r'<meta name="description" content="([^"]*)"')


def meta_re(prop: str) -> re.Pattern:
    return re.compile(r'(<meta (?:property|name)="' + re.escape(prop) + r'" content=")([^"]*)(")')


OG_DESC = meta_re("og:description")
TW_DESC = meta_re("twitter:description")
OG_URL = meta_re("og:url")
OG_TYPE = meta_re("og:type")


def is_home(page: Path, root: Path) -> bool:
    rel = page.relative_to(root).as_posix()
    return rel == "index.html" or re.fullmatch(r"[a-z]{2}(-[a-z]+)?/index\.html", rel) is not None


def fix_page(text: str, home: bool) -> str:
    text = ALTERNATE.sub(r"\1\2\3", text)
    canonical = CANONICAL.search(text)
    if canonical:
        url = canonical.group(1)
        text = OG_URL.sub(lambda m: m.group(1) + url + m.group(3), text, count=1)
    desc = DESCRIPTION.search(text)
    if desc and desc.group(1).strip():
        value = desc.group(1)
        for pattern in (OG_DESC, TW_DESC):
            text = pattern.sub(lambda m: m.group(1) + value + m.group(3), text, count=1)
    if home:
        text = OG_TYPE.sub(r"\1website\3", text, count=1)
    return text


def prune(root: Path) -> int:
    referenced = set()
    for f in list(root.rglob("*.html")) + list(root.rglob("*.xml")):
        for ref in re.findall(r'(?:href|src|content)="([^"]+)"|<loc>([^<]+)</loc>', f.read_text(errors="replace")):
            referenced.add(html.unescape(ref[0] or ref[1]))
    removed = 0
    for name in STRAY:
        for f in root.rglob(name):
            if f.parent == root:
                continue
            rel = f.relative_to(root).as_posix()
            if any(r.endswith("/" + rel) for r in referenced):
                continue
            f.unlink()
            removed += 1
    return removed


def main() -> int:
    roots = [Path(a) for a in sys.argv[1:]]
    if not roots:
        print("usage: seo_head.py <theme-output-dir>...", file=sys.stderr)
        return 2
    for root in roots:
        changed = 0
        for page in root.rglob("*.html"):
            text = page.read_text(encoding="utf-8")
            fixed = fix_page(text, is_home(page, root))
            if fixed != text:
                page.write_text(fixed, encoding="utf-8")
                changed += 1
        for sitemap in root.glob("sitemap-*.xml"):
            text = sitemap.read_text(encoding="utf-8")
            fixed = ALTERNATE.sub(r"\1\2\3", re.sub(r"(<loc>[^<]*?)index\.html(</loc>)", r"\1\2", text))
            if fixed != text:
                sitemap.write_text(fixed, encoding="utf-8")
        removed = prune(root)
        print(f"seo-head: {root}: {changed} page(s) aligned, {removed} stray file(s) removed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
