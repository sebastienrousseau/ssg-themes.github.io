#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Make a built theme's head agree with its canonical URLs.

ssg 0.0.77 leaves five search-engine faults in every built theme. Each is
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
5. Some pages with a translation get no `hreflang` alternates at all, and
   their language menu leads to the home page (56 of 642 in v0.0.7; what
   sets those pages apart is not known). Both are written here from the
   `translation_key` the two pages share.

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

import index_policy

STRAY = ("robots.txt", "sitemap.xml", "news-sitemap.xml", "rss.xml", "manifest.json")
ALTERNATE = re.compile(r'(<(?:link|xhtml:link)\b[^>]*\bhreflang="[^"]*"[^>]*\bhref=")([^"]*?)index\.html(")')
HREFLANG_LINK = re.compile(r'\s*<link\b[^>]*\bhreflang="[^"]*"[^>]*\bhref="([^"]*)"[^>]*/?>')
INTERNAL_INDEX_HREF = re.compile(r'(\bhref="/[^"#?]*?/)index\.html([#?"])')
CANONICAL = re.compile(r'<link rel="canonical" href="([^"]+)"')
DESCRIPTION = re.compile(r'<meta name="description" content="([^"]*)"')
ROBOTS_META = re.compile(r'<meta name="robots" content="([^"]*)"')
NARRATIVE_ASIDE = re.compile(
    r'<aside\b([^>]*\bclass="[^"]*\b(?P<kind>post-lead|author-card)\b[^"]*"[^>]*)>([\s\S]*?)</aside>',
    re.IGNORECASE,
)
DEFAULT_ARIA = {"post-lead": "Article summary", "author-card": "About the author"}
THEMES_DIR = Path(__file__).resolve().parents[1] / "themes"


def meta_re(prop: str) -> re.Pattern:
    return re.compile(r'(<meta (?:property|name)="' + re.escape(prop) + r'" content=")([^"]*)(")')


OG_DESC = meta_re("og:description")
TW_DESC = meta_re("twitter:description")
OG_URL = meta_re("og:url")
OG_TYPE = meta_re("og:type")


def is_home(page: Path, root: Path) -> bool:
    rel = page.relative_to(root).as_posix()
    return rel == "index.html" or re.fullmatch(r"[a-z]{2}(-[a-z]+)?/index\.html", rel) is not None


def _promote_narrative_aside(match: re.Match) -> str:
    attrs, kind, inner = match.group(1), match.group("kind").lower(), match.group(3)
    if "aria-label=" not in attrs.lower() and "aria-labelledby=" not in attrs.lower():
        attrs = f'{attrs} aria-label="{DEFAULT_ARIA[kind]}"'
    return f"<section{attrs}>{inner}</section>"


def fix_page(text: str, home: bool, force_noindex: bool = False) -> str:
    text = ALTERNATE.sub(r"\1\2\3", text)
    text = INTERNAL_INDEX_HREF.sub(r"\1\2", text)
    text = NARRATIVE_ASIDE.sub(_promote_narrative_aside, text)
    if force_noindex:
        text, n = ROBOTS_META.subn('<meta name="robots" content="noindex, follow"', text, count=1)
        if n == 0:
            text = text.replace("</head>", '<meta name="robots" content="noindex, follow"></head>', 1)
    robots = ROBOTS_META.search(text)
    if robots and "noindex" in robots.group(1).lower():
        text = HREFLANG_LINK.sub("", text)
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


def _source_requests_noindex(page: Path, root: Path) -> bool:
    if root.parent.name != "public":
        return False
    content_dir = THEMES_DIR / root.name / "content"
    if not content_dir.is_dir():
        return False
    rel = page.relative_to(root).as_posix()
    stem = rel.removesuffix("/index.html") if rel.endswith("/index.html") else rel.removesuffix(".html")
    md = content_dir / ("index.md" if stem == "index.html" else f"{stem}.md")
    if not md.is_file():
        return False
    head = md.read_text(encoding="utf-8", errors="ignore")[:4096]
    return bool(re.search(r'^robots:\s*["\']?[^"\'\n]*noindex', head, re.MULTILINE | re.IGNORECASE))


def language_pairs(content: Path) -> list[tuple[str, str]]:
    """(English, French) output folders of the pages sharing a translation_key."""
    keys: dict[str, dict[str, str]] = {}
    for md in sorted(content.rglob("*.md")):
        key = re.search(r'^translation_key:\s*["\']?([^"\'\n]+)', md.read_text(encoding="utf-8"), re.MULTILINE)
        rel = md.relative_to(content).with_suffix("").as_posix()
        folder = "" if rel == "index" else rel.removesuffix("index").rstrip("/") + "/"
        if key:
            keys.setdefault(key.group(1), {})["fr" if folder.startswith("fr/") else "en"] = folder
    return [(pair["en"], pair["fr"]) for pair in keys.values() if len(pair) == 2]


def aim_language_menu(text: str, english: str, french: str) -> str:
    """Point the header's two language links at this page's two editions."""
    for lang, url in (("en", english), ("fr", french)):
        path = "/" + url.split("//", 1)[-1].split("/", 1)[1]
        text = re.sub(rf'(<a class="ap-lang-item" href=")[^"]*("[^>]*\bdata-lang="{lang}")',
                      lambda m, to=path: m.group(1) + to + m.group(2), text)
    return text


def indexable_pair(root: Path, pair: tuple[str, str]) -> list[tuple[Path, str]]:
    """Both pages of a pair with their markup, or nothing when either is not
    built, has no canonical address or asks not to be indexed."""
    pages = [root / folder / "index.html" for folder in pair]
    if not all(page.is_file() for page in pages):
        return []
    found = [(page, page.read_text(encoding="utf-8")) for page in pages]
    for _, text in found:
        robots = ROBOTS_META.search(text)
        if not CANONICAL.search(text) or (robots and "noindex" in robots.group(1).lower()):
            return []
    return found


def add_missing_alternates(root: Path, content: Path) -> int:
    """Name the other language on every indexable page that names none."""
    changed = 0
    for pair in language_pairs(content):
        found = indexable_pair(root, pair)
        if not found:
            continue
        english, french = (CANONICAL.search(text).group(1) for _, text in found)
        links = "".join(f'<link rel="alternate" hreflang="{lang}" href="{url}" />\n'
                        for lang, url in (("en-GB", english), ("fr", french), ("x-default", english)))
        for page, text in found:
            if HREFLANG_LINK.search(text):
                continue
            text = text.replace('<link rel="canonical"', links + '<link rel="canonical"', 1)
            page.write_text(aim_language_menu(text, english, french), encoding="utf-8")
            changed += 1
    return changed


def _strip_hreflang_to_noindex(root: Path) -> int:
    noindex_urls: set[str] = set()
    pages = list(root.rglob("*.html"))
    for page in pages:
        text = page.read_text(encoding="utf-8")
        robots = ROBOTS_META.search(text)
        canon = CANONICAL.search(text)
        if robots and "noindex" in robots.group(1).lower() and canon:
            noindex_urls.add(canon.group(1))
    if not noindex_urls:
        return 0
    touched = 0
    for page in pages:
        text = page.read_text(encoding="utf-8")
        cleaned = HREFLANG_LINK.sub(lambda m: "" if m.group(1) in noindex_urls else m.group(0), text)
        if cleaned != text:
            page.write_text(cleaned, encoding="utf-8")
            touched += 1
    return touched


def prune(root: Path) -> int:
    referenced = set()
    for f in list(root.rglob("*.html")) + list(root.rglob("*.xml")):
        for ref in re.findall(r'(?:href|src|content)="([^"]+)"|<loc>([^<]+)</loc>', f.read_text(errors="replace")):
            referenced.add(html.unescape(ref[0] or ref[1]))
    removed = 0
    for name in STRAY:
        for f in root.rglob(name):
            rel = f.relative_to(root).as_posix()
            if f.parent == root:
                if name == "news-sitemap.xml":
                    cleaned = re.sub(
                        r"\s*<url>\s*<loc>\s*</loc>[\s\S]*?</url>",
                        "",
                        f.read_text(errors="replace"),
                    )
                    if not re.search(r"<loc>\s*https?://[^<\s]+\s*</loc>", cleaned):
                        f.unlink()
                        removed += 1
                    elif cleaned != f.read_text(errors="replace"):
                        f.write_text(cleaned, encoding="utf-8")
                continue
            if any(r.endswith("/" + rel) for r in referenced):
                continue
            f.unlink()
            removed += 1
    for sm in root.glob("sitemap-*.xml"):
        rel = sm.relative_to(root).as_posix()
        if not any(r.endswith("/" + rel) for r in referenced):
            sm.unlink()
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
            fixed = fix_page(text, is_home(page, root), _source_requests_noindex(page, root))
            if fixed != text:
                page.write_text(fixed, encoding="utf-8")
                changed += 1
        changed += _strip_hreflang_to_noindex(root)
        changed += add_missing_alternates(root, THEMES_DIR / root.name / "content")
        hidden = index_policy.apply(root)
        for sitemap in root.glob("sitemap-*.xml"):
            text = sitemap.read_text(encoding="utf-8")
            fixed = ALTERNATE.sub(r"\1\2\3", re.sub(r"(<loc>[^<]*?)index\.html(</loc>)", r"\1\2", text))
            if fixed != text:
                sitemap.write_text(fixed, encoding="utf-8")
        removed = prune(root)
        print(f"seo-head: {root}: {changed} page(s) aligned, {removed} stray file(s) removed, {hidden} thin sample page(s) kept out of search")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
