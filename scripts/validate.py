#!/usr/bin/env python3
"""Structural gate for the theme monorepo.

Checks the things a theme registry and a downstream user rely on, and the
specific regressions that shipped in 1.0.0:

  * manifests present, agreeing with each other and with the directory name
  * required layouts, partials, config, docs and screenshots present
  * every layout inherits from `base.html` rather than duplicating a shell
  * page copy uses `{{!content}}` (unescaped), never `{{content}}`
  * the navigation disclosure button that the stylesheet reveals exists
  * every heading level has the same proportional bottom rhythm
  * every footer carries the required linked SSG and Skeletonic credit
  * every theme uses IDE's canonical system/light/dark mode control
  * no third-party host, tracker or CDN reference anywhere in the sources
  * no leftover personal identifiers from the 1.0.0 Atlas snapshot
  * no site, product or person name in a theme renamed to be anonymous
  * every `translation_key` resolves in every locale a theme declares
  * every bilingual theme carries the shared language selector unchanged
    (shared/lang-switch/, see scripts/lang_switch.py)
  * every theme sets type only in the Skeletonic system and mono stacks,
    with no @font-face and no font file (see scripts/font_stack.py)

The last check exists because a missing translation does not break a
build: the generator's i18n plugin simply emits no `hreflang` alternates
for a page it cannot pair, and the page ships looking fine while its
alternates have silently vanished. That is the exact failure mode that
made the first multi-locale attempt invisible, so it is a hard failure
here.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

import font_stack
import gallery_cards
import lang_pairs
import lang_switch

CATEGORIES = ("Blog", "Developer Tools", "Documentation", "Marketing", "Portfolio", "Publication")

THEMES = (
    "research", "product", "dashboard", "investment", "ecommerce",
    "portfolio", "saas", "docs", "app", "generator", "blog", "advisor",
    "ide", "academic", "cli", "audio", "science", "payments", "club",
    "accounting", "opensource", "specification", "platform", "font",
    "planner", "security", "ai", "banking", "data", "consulting",
)

REQUIRED_FILES = (
    "theme.toml",
    "theme.json",
    "ssg.toml",
    "README.md",
    "CHANGELOG.md",
    "images/screenshot.png",
    "images/tn.png",
    "content/content.schema.toml",
    "_layouts/base.html",
    "_layouts/header.html",
    "_layouts/footer.html",
    "_layouts/page.html",
    "_layouts/index.html",
    "_layouts/404.html",
    "_layouts/skeletonic.min.css",
    "_layouts/styles.css",
    "_layouts/main.js",
    "_layouts/theme-init.js",
)

# Every theme loads the exact audited Skeletonic Core before theme-specific CSS.
SKELETONIC_CORE_SHA256 = (
    "cab5b7bd5996127c172c78ca8ba7302b7bcd41a741667f63d394ff0d93ff4759"
)

HEADING_RHYTHM_RULE = (
    ":where(h1, h2, h3, h4, h5, h6) { padding-block-end: calc(1em / var(--gr) / var(--gr)); }"
)
FOOTER_CREDIT_LINK_RULE = (
    ".site-footer .footer-credit a { display: inline; min-width: 0; min-height: 0; "
    "padding: 0; margin: 0; white-space: nowrap; }"
)
# The gallery's own footer keeps this linked credit. The SSG link carries
# `made-with-ssg` because SSG's own quality gate looks for that class in
# every footer; without it each page fails pillar 6 ("Footer missing 'Made
# with SSG' link") in the generator's audit report.
SHOWCASE_CREDIT_MARKUP = (
    'Made with ❤️ in London. Built with '
    '<a class="made-with-ssg" href="https://static-site-generator.com/">SSG</a> and '
    '<a href="https://skeletonic.com/">Skeletonic CSS</a>.'
)
# Every theme credits the generator the way sebastienrousseau.com does: one
# "Made with Static Site Generator" link in the footer's legal line, to a
# page on the site itself that presents Static Site Generator and
# Skeletonic. Site-tier footers render the label and path from front-matter
# keys with this text as the fallback, so a live site that sets no key still
# shows it. The link keeps `made-with-ssg` for SSG's pillar 6 (see above).
FOOTER_CREDIT_LABEL = "Made with Static Site Generator"
FOOTER_CREDIT_PATH = "made-with-static-site-generator/"
FOOTER_CREDIT_PAGE = "content/made-with-static-site-generator.md"
FOOTER_CREDIT_PAGE_FR = "content/fr/fait-avec-static-site-generator.md"
FOOTER_CREDIT_RETIRED = "Made with ❤️ in London"
FOOTER_CREDIT_LINK_RE = re.compile(
    r'<a\b([^>]*\bclass="made-with-ssg"[^>]*)>(.*?)</a>', re.DOTALL
)
# TEMPORARY: themes whose design passes are still open on other branches
# and will add the credit link and page themselves. Empty this set as each
# pass merges; it must end empty (AGENTS.md invariant 5).
PENDING_CREDIT: frozenset[str] = frozenset()

# The shared FAQ component (owner request, 2026-12-20): every theme ships a
# question list with one markup contract and one stylesheet block, copied
# from scripts/faq-block.css with only the five --faq-* token values
# changed to the theme's own colours.
FAQ_BLOCK_FILE = Path(__file__).resolve().parent / "faq-block.css"
FAQ_BLOCK_START = "/* ==========================================================================\n   FAQ: the gallery"
FAQ_BLOCK_END = "/* End FAQ. */"
FAQ_TOKEN_RE = re.compile(r"(  --faq-(?:ink|soft|line|accent|focus): )[^;\n]+;")
FAQ_SECTION_RE = re.compile(r'<section class="faq[ "][^>]*>.*?</section>', re.DOTALL)
FAQ_ITEM_RE = re.compile(r'<details class="faq-item"[^>]*>(.*?)</details>', re.DOTALL)

# Hosts and vendor names that must never reappear in theme sources.
FORBIDDEN = (
    "cdn.jsdelivr.net",
    "unpkg.com",
    "fonts.googleapis.com",
    "fonts.gstatic.com",
    "googletagmanager.com",
    "google-analytics.com",
    "clarity.ms",
    "cloudflareinsights.com",
    "formspree.io",
    "open.spotify.com",
    "cloudcdn.pro",
    "bootstrap@",
    "sebastienrousseau.com",
    "orcid.org",
)

# The owner's rule serves every image and video from cloudcdn.pro, so a
# media URL on it is first party in every theme. Any other use of the
# host (a script, a stylesheet, a bare mention) is still a third-party
# reference, unless a site theme lists it in `allowed_origins`.
CDN_MEDIA_URL = re.compile(
    r"https://cloudcdn\.pro/[a-z0-9_./{}-]+?\.(?:avif|gif|ico|jpe?g|mp4|png|webm|webp)\b"
)
# The CSP that lets those images load names the host in img-src alone.
CDN_IMG_SRC = re.compile(r"(img-src[^;\"]*?)\shttps://cloudcdn\.pro\b")


def forbidden_hosts(text: str, allowed: frozenset[str]) -> list[str]:
    """Forbidden hosts a theme file names, outside CloudCDN media URLs."""
    lowered = CDN_IMG_SRC.sub(r"\1", CDN_MEDIA_URL.sub("", text.lower()))
    return [needle for needle in FORBIDDEN
            if needle in lowered and needle not in allowed]


# Themes are anonymous: named for what they are for, never for a site,
# product or person, and so are their manifests, samples and layouts. The
# themes below were renamed from brand names on 2026-12-08 or arrived
# anonymous from a live site after that, and these are the names they
# shed, matched case-insensitively anywhere in the theme.
# A site keeps its brand in its own config and front matter. The gallery's
# own repository and the generator credit are the only owner URLs allowed.
ANONYMOUS_THEMES = (
    "audio", "cli", "club", "generator", "payments", "academic",
    "science", "app", "accounting", "opensource", "specification",
    "platform", "font", "planner", "security", "ai", "banking", "data",
    "consulting",
)
BRAND_NAMES = (
    "rousseau", "sebastien", "audioanalyser", "corrallib", "corralctl",
    "crypto-service", "crypto service suite", "eaglerex", "eagle rex",
    "jspassgen", "kyberlib", "pain001", "rustlogs", "vrdlib", "passmcp",
    "camt053", "hshlib", "password-generator.pro", "password generator pro",
    "minifunctions", "mini functions", "mini-functions", "formspree",
    "frontmatter-gen", "frontmatter gen", "satellion", "open-sans",
    "l90s", "noyalib", "nucleusflow", "nucleus flow", "oxml",
    "wiserone", "wiser one",
    "whitecollarboxing", "white collar boxing", "anchor hall",
    "rousseau-agent",
    "pacs008", "askiso",
    "sine-wave-generator", "sine wave generator",
    "maccfg",
    "iceunit",
    "bamidele",
    "bamidelealy",
)
# Brand names too short to match inside other text: these fail only as
# whole words, so "uon" is caught in "uon.me" or "uon-exec" but not in
# base64 image data or a longer word that happens to hold the letters.
BRAND_WORDS = ("uon",)
OWNER_URLS_ALLOWED = (
    "github.com/sebastienrousseau/ssg-themes.github.io",
    "github.com/sebastienrousseau/static-site-generator",
)
# Credits a theme may give by name, as theme -> allowed text. The audio
# theme draws its waves with Sine Wave Generator and credits it, with a link,
# on purpose (the owner's cross-marketing); every other theme stays anonymous.
CREDITS_ALLOWED = {
    "audio": (
        "github.com/sebastienrousseau/sine-wave-generator",
        "sine wave generator",
    ),
}

# Screenshot sizes required by theme registries (Hugo's is the strictest).
MIN_SCREENSHOT = (1500, 1000)
MIN_THUMBNAIL = (900, 600)


def png_size(path: Path) -> tuple[int, int] | None:
    """Reads width/height from a PNG IHDR without an image library."""
    data = path.read_bytes()[:33]
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")


def front_matter(path: Path) -> dict[str, str] | None:
    """Reads the scalar `key: value` pairs of a YAML front-matter block.

    Deliberately not a YAML parser: the themes only ever use quoted or
    bare scalars, and pulling in PyYAML for five keys would add a
    dependency to a gate that must run anywhere `python3` does. Returns
    None when the file carries no `---` fenced block.
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    out: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return out
        if not line or line.lstrip().startswith("#"):
            continue
        key, sep, value = line.partition(":")
        if not sep or key != key.strip() or " " in key.strip():
            continue
        out[key.strip()] = value.strip().strip('"').strip("'")
    return None  # unterminated front matter


def locales_of(theme: Path) -> tuple[str, list[str]] | None:
    """Returns `(default_locale, locales)` from the theme's `[i18n]`
    section, or None for a single-locale theme."""
    config = theme / "ssg.toml"
    if not config.is_file():
        return None
    try:
        data = tomllib.loads(config.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        return None
    i18n = data.get("i18n")
    if not isinstance(i18n, dict):
        return None
    locales = i18n.get("locales")
    if not isinstance(locales, list) or len(locales) < 2:
        return None
    return str(i18n.get("default_locale", locales[0])), [str(l) for l in locales]


def check_translations(theme: Path, name: str) -> list[str]:
    """Fails when a `translation_key` does not resolve in every locale.

    A page's locale is its first content-relative directory when that
    directory names a declared locale, and the default locale otherwise
    — the root-hosted-default-locale layout the generator expects.
    """
    errors: list[str] = []
    config = locales_of(theme)
    if config is None:
        return errors
    default_locale, locales = config

    content = theme / "content"
    # key -> locale -> [relative paths]
    matrix: dict[str, dict[str, list[str]]] = {}

    for md in sorted(content.rglob("*.md")):
        rel = md.relative_to(content)
        head = rel.parts[0] if len(rel.parts) > 1 else ""
        locale = head if head in locales else default_locale

        fm = front_matter(md)
        if fm is None:
            errors.append(f"{name}: content/{rel} has no YAML front matter")
            continue
        key = fm.get("translation_key", "").strip()
        if not key:
            errors.append(
                f"{name}: content/{rel} declares no translation_key; "
                f"with {len(locales)} locales configured every page needs "
                "one or its hreflang alternates are dropped silently"
            )
            continue
        matrix.setdefault(key, {}).setdefault(locale, []).append(str(rel))

    for key in sorted(matrix):
        by_locale = matrix[key]
        missing = [loc for loc in locales if loc not in by_locale]
        if missing:
            have = ", ".join(
                f"{loc}={by_locale[loc][0]}" for loc in sorted(by_locale)
            )
            errors.append(
                f"{name}: translation_key {key!r} resolves in "
                f"{len(by_locale)}/{len(locales)} locales — missing "
                f"{', '.join(missing)} (have {have})"
            )
        for loc, paths in sorted(by_locale.items()):
            if len(paths) > 1:
                errors.append(
                    f"{name}: translation_key {key!r} is claimed by "
                    f"{len(paths)} pages in locale {loc}: "
                    f"{', '.join(sorted(paths))}"
                )

    return errors


# OS and editor droppings that must not enter history. Checked against the
# git index rather than the filesystem: `.DS_Store` is gitignored and macOS
# recreates it whenever Finder touches a directory, so testing for mere
# presence failed this gate on every macOS working copy while the repository
# itself was perfectly clean.
JUNK_NAMES = (".DS_Store", "Thumbs.db", ".AppleDouble")


def tracked_junk(root: Path) -> list[str]:
    """Returns an error for each junk file actually tracked by git."""
    try:
        out = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=root,
            capture_output=True,
            check=True,
            text=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        # Not a git checkout (a release tarball, say) — nothing to assert.
        return []

    return [
        f"repo: {path} is tracked by git and should not be"
        for path in out.split("\0")
        if path and Path(path).name in JUNK_NAMES
    ]


# Paths that were live before the themes were renamed. Each must keep
# resolving — silently turning a working URL into a 404 is the failure this
# guards against, and it is invisible without a check because the build
# succeeds either way.
# The brand-named themes were renamed on 2026-12-08; the slugs below had
# been deployed from main. A rename whose theme was later retired is
# listed with the retired themes instead. Keep in step with
# LEGACY_RENAMES in build.sh. The themes were renamed again on 2026-12-20,
# each to the one-word keyword it is searched for; those slugs follow.
LEGACY_PATHS = {
    "assistant": "ai",
    "audioanalyser": "audio",
    "corrallib": "cli",
    "jspassgen": "generator",
    "pain001": "payments",
    "passmcp": "app",
    "sebastienrousseau": "academic",
    "vrdlib": "science",
    "almanac": "planner",
    "atlas": "research",
    "avela": "ai",
    "cadence": "product",
    "control-centre": "dashboard",
    "counsel": "consulting",
    "covenant": "investment",
    "entropy": "science",
    "fleet": "cli",
    "hearth": "ecommerce",
    "kairo": "portfolio",
    "keyless": "security",
    "kinetic": "saas",
    "launch": "opensource",
    "lucid": "docs",
    "metadata": "specification",
    "orbit": "platform",
    "passphrase": "generator",
    "profile": "academic",
    "relay": "app",
    "remit": "payments",
    "ride": "club",
    "settlement": "banking",
    "specimen": "font",
    "spectrum": "audio",
    "stablo": "blog",
    "statement": "accounting",
    "steward": "advisor",
    "voxt": "ide",
    "workspace": "data",
    "cycling": "club",
}
# Renamed themes whose French root (/<slug>/fr/) also keeps a stub.
LEGACY_WITH_FR = frozenset({
    "atlas", "avela", "cadence", "control-centre", "counsel", "covenant",
    "entropy", "fleet", "hearth", "kairo", "kinetic", "lucid", "passphrase",
    "profile", "relay", "remit", "settlement", "spectrum", "stablo",
    "steward", "voxt",
})

# Retired themes and the closest kept theme their paths redirect to, and
# the ones whose French root (/<slug>/fr/) also keeps a stub, read from
# scripts/retired-themes.txt, the list build.sh writes their stubs from.
# Their deep pages come from scripts/retired-pages.txt, as old path: new
# path under public/; each keeps a stub of its own, the only pages besides
# the root stubs a retired slug may hold.
RETIRED_THEMES_FILE = Path(__file__).resolve().parent / "retired-themes.txt"
RETIRED_PAGES_FILE = Path(__file__).resolve().parent / "retired-pages.txt"


def data_rows(path: Path) -> list[list[str]]:
    """The whitespace-separated fields of each line of `path`, skipping
    blank and comment lines."""
    return [
        line.split() for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]


def load_retired_pages(path: Path = RETIRED_PAGES_FILE) -> dict[str, str]:
    """The `old new` pairs of `path`."""
    return {old: new for old, new in data_rows(path)}


RETIRED_ROWS = data_rows(RETIRED_THEMES_FILE)
RETIRED_PATHS = {row[0]: row[1] for row in RETIRED_ROWS}
RETIRED_WITH_FR = frozenset(row[0] for row in RETIRED_ROWS if row[2:] == ["fr"])
RETIRED_PAGES = load_retired_pages()


def site_theme_manifest(theme: Path) -> dict:
    """theme.toml of a `tier = "site"` theme, or {} for a gallery archetype.

    A site theme is one live site's own theme published here. It keeps the
    structural contract (shell + partials + extends, required files, schema,
    translations) but not the gallery's shared chrome: the IDE mode control,
    the heading rhythm rule and the SSG credit are one implementation the
    archetypes share, and a site theme ships its own. The hosts it may name
    as first party are declared under `allowed_origins`; everything else
    still fails the no-third-party scan.
    """
    manifest = theme / "theme.toml"
    if not manifest.is_file():
        return {}
    try:
        data = tomllib.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        return {}
    return data if data.get("tier") == "site" else {}


def check_legacy_redirects(root: Path) -> list[str]:
    """Fails when a renamed theme's old path stops resolving.

    Only meaningful after a build; skipped when `public/` is absent so the
    source-only gates stay runnable on a clean checkout.
    """
    public = root / "public"
    if not public.is_dir():
        return []

    errors: list[str] = []
    for legacy, target in sorted(LEGACY_PATHS.items()):
        stubs = [(legacy, target)]
        if legacy in LEGACY_WITH_FR:
            stubs.append((f"{legacy}/fr", f"{target}/fr"))
        for old, new in stubs:
            errors.extend(legacy_stub_errors(public, old, new))
    return errors


def legacy_stub_errors(public: Path, legacy: str, target: str) -> list[str]:
    """Faults of one renamed theme's redirect stub at /<legacy>/."""
    page = public / legacy / "index.html"
    if not page.is_file():
        return [
            (
                f"repo: legacy path /{legacy}/ no longer resolves — it is "
                f"live today and must redirect to /{target}/"
            )
        ]
    html = page.read_text(encoding="utf-8", errors="replace")
    errors = []
    if f"/{target}/" not in html:
        errors.append(f"repo: /{legacy}/ exists but does not point at /{target}/")
    if "canonical" not in html:
        errors.append(f"repo: /{legacy}/ redirect has no canonical link")
    return errors


def retired_stub_errors(public: Path, page: Path, target: str) -> list[str]:
    """Faults of one retired theme's redirect stub at `page`."""
    rel = "/" + page.parent.relative_to(public).as_posix() + "/"
    if not page.is_file():
        return [f"repo: retired path {rel} must redirect to /{target}/"]
    html = page.read_text(encoding="utf-8", errors="replace")
    errors = []
    if f"/{target}/" not in html:
        errors.append(f"repo: {rel} exists but does not point at /{target}/")
    if 'rel="canonical"' not in html or "noindex" not in html:
        errors.append(f"repo: {rel} redirect needs a canonical and noindex")
    return errors


def retired_page_stubs(slug: str) -> dict[str, str]:
    """The moved deep pages of retired theme `slug`, old path to new."""
    return {
        old: new for old, new in RETIRED_PAGES.items()
        if old.split("/", 1)[0] == slug
    }


def check_retired_redirects(root: Path) -> list[str]:
    """Fails when a retired theme's path stops resolving, or still serves
    anything other than its redirect stubs.

    Only meaningful after a build; skipped when `public/` is absent.
    """
    public = root / "public"
    if not public.is_dir():
        return []

    errors: list[str] = []
    for slug, target in sorted(RETIRED_PATHS.items()):
        if (root / "themes" / slug).exists():
            errors.append(f"repo: themes/{slug} is retired but still on disk")
        stubs = {public / slug / "index.html"}
        if slug in RETIRED_WITH_FR:
            stubs.add(public / slug / "fr" / "index.html")
        for page in sorted(stubs):
            errors.extend(retired_stub_errors(public, page, target))
        moved = retired_page_stubs(slug)
        for page, dest in sorted(moved.items()):
            errors.extend(retired_stub_errors(public, public / page / "index.html", dest))
        stubs |= {public / page / "index.html" for page in moved}
        for page in sorted((public / slug).rglob("*.html")):
            if page not in stubs:
                errors.append(
                    f"repo: {page.relative_to(public)} is a page of the "
                    f"retired {slug} theme; only its redirect stubs may stay"
                )
    return errors


def brands_named(text: str) -> list[str]:
    """The banned brands in lower-cased `text`, owner URLs already removed."""
    found = [brand for brand in BRAND_NAMES if brand in text]
    found += [
        word for word in BRAND_WORDS
        if re.search(rf"(?<![a-z0-9]){re.escape(word)}(?![a-z0-9])", text)
    ]
    return found


def check_anonymous(theme: Path, name: str) -> list[str]:
    """Fails when an anonymous theme names a site, product or person."""
    errors: list[str] = []
    for path in sorted(theme.rglob("*")):
        # A licence text under LICENSES/ is a legal notice whose copyright
        # line must be kept as written, not branding.
        if not path.is_file() or "LICENSES" in path.relative_to(theme).parts:
            continue
        try:
            text = path.read_text(encoding="utf-8").lower()
        except (OSError, UnicodeDecodeError):
            continue
        for url in OWNER_URLS_ALLOWED + CREDITS_ALLOWED.get(name, ()):
            text = text.replace(url, "")
        errors.extend(
            f"{name}: {path.relative_to(theme)} names {brand!r}; "
            "an anonymous theme takes brands from site front matter"
            for brand in brands_named(text)
        )
    return errors


HEAD_RE = re.compile(r"<head\b.*?</head>", re.DOTALL | re.IGNORECASE)
COMMENT_RE = re.compile(r"<!--(.*?)-->", re.DOTALL)
PARTIAL_RE = re.compile(r"\{\{>\s*([\w/.-]+)")
QUOTES = "'\"\u2018\u2019\u201c\u201d"


def head_regions(theme: Path) -> list[tuple[Path, str, int]]:
    """Each layout's <head>, and every partial it includes, as (file, text, offset).

    The offset is where the text starts in its file, for line numbers.
    """
    layouts = theme / "_layouts"
    regions: list[tuple[Path, str, int]] = []
    for path in sorted(layouts.glob("*.html")):
        text = path.read_text(encoding="utf-8")
        head = HEAD_RE.search(text)
        if not head:
            continue
        regions.append((path, head.group(0), head.start()))
        for include in PARTIAL_RE.findall(head.group(0)):
            stem = include.rsplit("/", 1)[-1]
            for partial in sorted(layouts.rglob(f"{stem}.html")):
                regions.append((partial, partial.read_text(encoding="utf-8"), 0))
    return regions


def check_head_comments(theme: Path, name: str) -> list[str]:
    """Fails on a quote or apostrophe inside a comment in a layout's <head>.

    ssg 0.0.77's SRI pillar misreads a <head> holding a comment with an
    unpaired apostrophe and reports "SRI mismatch" for a correct hash,
    which fails a site's build. Any quote is refused, so a pair cannot
    become unpaired in a later edit. Partials included in a <head> count.
    """
    errors: list[str] = []
    seen: set[tuple[Path, int]] = set()
    for path, region, offset in head_regions(theme):
        text = path.read_text(encoding="utf-8")
        for comment in COMMENT_RE.finditer(region):
            line = text.count("\n", 0, offset + comment.start()) + 1
            if (path, line) in seen or not any(q in comment.group(1) for q in QUOTES):
                continue
            seen.add((path, line))
            errors.append(
                f"{name}: {path.relative_to(theme).as_posix()}:{line} has a quote "
                "in a <head> comment; ssg's SRI check misreads it, so reword it"
            )
    return errors


def check_footer_credit(theme: Path, name: str) -> list[str]:
    """Fails when a theme lacks the "Made with Static Site Generator" link
    in its footer or the page it points to (and its French twin)."""
    errors: list[str] = []
    footer = theme / "_layouts" / "footer.html"
    text = footer.read_text(encoding="utf-8") if footer.is_file() else ""
    links = FOOTER_CREDIT_LINK_RE.findall(text)
    if len(links) != 1:
        errors.append(
            f"{name}: footer.html must hold exactly one made-with-ssg link, "
            f"found {len(links)}"
        )
    for attrs, label in links:
        href = re.search(r'\bhref="([^"]*)"', attrs)
        if href is None or FOOTER_CREDIT_PATH not in href.group(1):
            errors.append(
                f"{name}: footer credit must link to the theme's own "
                f"{FOOTER_CREDIT_PATH} page"
            )
        if FOOTER_CREDIT_LABEL not in label:
            errors.append(
                f"{name}: footer credit must read {FOOTER_CREDIT_LABEL!r} "
                "(as the fallback when a label key drives it)"
            )
    if FOOTER_CREDIT_RETIRED in text:
        errors.append(f"{name}: footer.html keeps the retired London credit")
    pages = [FOOTER_CREDIT_PAGE]
    if (theme / "content" / "fr").is_dir():
        pages.append(FOOTER_CREDIT_PAGE_FR)
    errors.extend(
        f"{name}: missing {page}, the page the footer credit links to"
        for page in pages
        if not (theme / page).is_file()
    )
    return errors


def faq_block(css: str) -> list[str]:
    """Every copy of the shared FAQ block in `css`, token values blanked."""
    blocks = []
    start = css.find(FAQ_BLOCK_START)
    while start != -1:
        end = css.find(FAQ_BLOCK_END, start)
        if end == -1:
            break
        blocks.append(FAQ_TOKEN_RE.sub(r"\1@;", css[start:end]))
        start = css.find(FAQ_BLOCK_START, end)
    return blocks


def faq_section_errors(where: str, section: str) -> list[str]:
    """Markup-contract failures for one <section class="faq"> block."""
    errors: list[str] = []
    opening = section[: section.index(">") + 1]
    if "aria-labelledby=" not in opening:
        errors.append(f"{where}: FAQ section needs aria-labelledby on its heading")
    if 'class="faq-list"' not in section:
        errors.append(f"{where}: FAQ section needs a .faq-list")
    tags = re.findall(r"<details\b[^>]*>", section)
    if not tags or any('class="faq-item"' not in tag for tag in tags):
        errors.append(f'{where}: every FAQ <details> must be class="faq-item"')
    for body in FAQ_ITEM_RE.findall(section):
        if not body.lstrip().startswith("<summary") or 'class="faq-answer"' not in body:
            errors.append(f"{where}: a .faq-item needs <summary> first, then a .faq-answer")
    return errors


def check_faq(theme: Path, name: str, template: str) -> list[str]:
    """The theme ships the shared FAQ: markup contract and CSS block."""
    errors: list[str] = []
    found = 0
    sources = sorted(theme.glob("content/**/*.md")) + sorted(theme.glob("_layouts/**/*.html"))
    for path in sources:
        text = path.read_text(encoding="utf-8").replace('\\"', '"')
        for section in FAQ_SECTION_RE.findall(text):
            found += 1
            where = f"{name}: {path.relative_to(theme).as_posix()}"
            errors.extend(faq_section_errors(where, section))
    if not found:
        return [f'{name}: no <section class="faq"> (the shared FAQ)']
    css_path = theme / "_layouts" / "styles.css"
    css = css_path.read_text(encoding="utf-8") if css_path.is_file() else ""
    wanted = faq_block(template)
    if faq_block(css) != wanted:
        errors.append(
            f"{name}: styles.css must hold scripts/faq-block.css exactly once, "
            "changing only the --faq-* token values"
        )
    return errors


def check_theme(root: Path, name: str) -> list[str]:
    errors: list[str] = []
    theme = root / "themes" / name

    if not theme.is_dir():
        return [f"{name}: directory missing"]

    for rel in REQUIRED_FILES:
        if not (theme / rel).is_file():
            errors.append(f"{name}: missing {rel}")

    # Check the same framework digest used by the Skeletonic preview.
    skeletonic = theme / "_layouts" / "skeletonic.min.css"
    base = theme / "_layouts" / "base.html"
    if skeletonic.is_file():
        digest = hashlib.sha256(skeletonic.read_bytes()).hexdigest()
        if digest != SKELETONIC_CORE_SHA256:
            errors.append(
                f"{name}: skeletonic.min.css does not match the audited Core "
                f"(sha256 {digest})"
            )
    if base.is_file():
        base_text = base.read_text(encoding="utf-8")
        core_link = re.search(
            r'href="[^"]*skeletonic\.min\.css"', base_text
        )
        theme_link = re.search(r'href="[^"]*styles\.css"', base_text)
        if core_link is None:
            errors.append(
                f"{name}: base.html does not load skeletonic.min.css"
            )
        elif theme_link is None and not site_theme_manifest(theme):
            errors.append(f"{name}: base.html does not load styles.css")
        elif theme_link is not None and core_link.start() > theme_link.start():
            errors.append(
                f"{name}: base.html loads styles.css before Skeletonic; "
                "Core must load first so theme overrides win"
            )

    # --- manifests agree with each other and with the directory ---
    tj = theme / "theme.json"
    if tj.is_file():
        try:
            data = json.loads(tj.read_text())
            if data.get("name") != name:
                errors.append(
                    f"{name}: theme.json name is {data.get('name')!r}, "
                    f"expected {name!r} (must match the directory)"
                )
            cat = data.get("category")
            if not cat:
                errors.append(f"{name}: theme.json missing category")
            elif cat not in CATEGORIES:
                errors.append(
                    f"{name}: theme.json category {cat!r} is not one of "
                    f"{', '.join(CATEGORIES)}"
                )
            for field in ("version", "license", "min_ssg_version",
                          "demosite", "screenshot"):
                if not data.get(field):
                    errors.append(f"{name}: theme.json missing {field}")
            if data.get("license") != "MIT":
                errors.append(
                    f"{name}: theme.json license is {data.get('license')!r}; "
                    "the repository LICENSE is MIT"
                )
        except (OSError, ValueError) as exc:
            errors.append(f"{name}: theme.json unreadable — {exc}")

    # --- screenshots at registry-required sizes ---
    for rel, (min_w, min_h) in (
        ("images/screenshot.png", MIN_SCREENSHOT),
        ("images/tn.png", MIN_THUMBNAIL),
    ):
        p = theme / rel
        if not p.is_file():
            continue
        size = png_size(p)
        if size is None:
            errors.append(f"{name}: {rel} is not a readable PNG")
        elif size[0] < min_w or size[1] < min_h:
            errors.append(
                f"{name}: {rel} is {size[0]}x{size[1]}, "
                f"registries require at least {min_w}x{min_h}"
            )

    layouts = sorted((theme / "_layouts").glob("*.html"))
    partials = {"base.html", "header.html", "footer.html"}

    for layout in layouts:
        text = layout.read_text(encoding="utf-8")

        # Escaped content renders Markdown output as visible source. This
        # is the 1.0.0 bug that forced every content body to stay empty.
        if re.search(r"\{\{\s*content\s*\}\}", text):
            errors.append(
                f"{name}: {layout.name} uses escaped {{{{content}}}}; "
                "use {{!content}} so Markdown renders as HTML"
            )

        if layout.name in partials:
            continue

        if "{{#extends" not in text:
            errors.append(
                f"{name}: {layout.name} does not extend base.html — "
                "the document shell must not be duplicated per layout"
            )
        if "<!DOCTYPE" in text.upper():
            errors.append(
                f"{name}: {layout.name} declares its own doctype; "
                "only base.html should"
            )

    # --- the control the stylesheet reveals must exist ---
    header = theme / "_layouts" / "header.html"
    css = theme / "_layouts" / "styles.css"
    site_manifest = site_theme_manifest(theme)
    if site_manifest:
        print(f"  note  {name}: site theme; gallery chrome fragments not required")
    if header.is_file() and css.is_file() and not site_manifest:
        header_text = header.read_text(encoding="utf-8")
        css_text = css.read_text(encoding="utf-8")
        if ".nav-toggle" in css_text and 'id="navToggle"' not in header_text:
            errors.append(
                f"{name}: styles.css styles .nav-toggle but header.html "
                "emits no #navToggle — mobile navigation would be unreachable"
            )
        if "aria-expanded" not in header_text:
            errors.append(f"{name}: nav disclosure lacks aria-expanded")
        if ":focus-visible" not in css_text:
            errors.append(f"{name}: styles.css defines no :focus-visible ring")
        if "prefers-reduced-motion" not in css_text:
            errors.append(
                f"{name}: styles.css has no prefers-reduced-motion block"
            )
        for fragment in (
            'class="theme-toggle"',
            'id="mode-toggle"',
            'id="mode-state" data-label-system=',
            '<span class="theme-icon" aria-hidden="true"></span>',
        ):
            if header_text.count(fragment) != 1:
                errors.append(
                    f"{name}: header.html must contain IDE mode-control "
                    f"fragment {fragment!r} exactly once"
                )
        for legacy in ('class="mode-toggle"', 'class="mode-btn"', 'icon-light', 'icon-dark'):
            if legacy in header_text:
                errors.append(
                    f"{name}: header.html retains legacy mode-control "
                    f"markup {legacy!r} instead of IDE's control"
                )
        for fragment in (
            "#mode-toggle.theme-toggle {",
            ":root:not([data-theme]) #mode-toggle .theme-icon::before {",
            ':root[data-theme="light"] #mode-toggle .theme-icon::before {',
            ':root[data-theme="dark"] #mode-toggle .theme-icon::before {',
        ):
            if fragment not in css_text:
                errors.append(
                    f"{name}: styles.css must contain IDE mode-control "
                    f"rule {fragment!r}"
                )
        if css_text.count(HEADING_RHYTHM_RULE) != 1:
            errors.append(
                f"{name}: styles.css must contain the shared proportional "
                "h1-h6 bottom-padding rule exactly once"
            )
        if css_text.count(FOOTER_CREDIT_LINK_RULE) != 1:
            errors.append(
                f"{name}: styles.css must normalize the linked footer "
                "credit as inline sentence text exactly once"
            )

    if name not in PENDING_CREDIT:
        errors.extend(check_footer_credit(theme, name))

    errors.extend(check_translations(theme, name))
    errors.extend(check_faq(theme, name, FAQ_BLOCK_FILE.read_text(encoding="utf-8")))
    if name in ANONYMOUS_THEMES:
        errors.extend(check_anonymous(theme, name))

    # --- no third-party or personal references anywhere in the theme ---
    allowed = frozenset(str(h).lower() for h in site_manifest.get("allowed_origins", []))
    for path in theme.rglob("*"):
        if not path.is_file() or path.suffix in {".png", ".jpg", ".ico", ".gz", ".zip"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        errors.extend(
            f"{name}: {path.relative_to(theme)} references {needle}"
            for needle in forbidden_hosts(text, allowed)
        )

    return errors


def check_registration(root: Path) -> list[str]:
    """Every theme on disk must be advertised where a reader looks for it.

    Adding a theme means touching several files, and the two that describe it
    to people — the showcase index and the README — are the two nothing
    validated. Docs was built, gated, packaged, deployed and served at
    /docs/ while the showcase homepage listed five themes and did not
    mention it, so the only way in was a URL you already knew.

    THEMES is checked against the directory listing as well, so a theme
    cannot be added to disk and left out of every gate that iterates it.
    """
    errors: list[str] = []

    def _has_non_os_file(directory: Path) -> bool:
        return any(f.name != ".DS_Store" for f in directory.rglob("*") if f.is_file())

    on_disk = sorted(
        d.name
        for d in (root / "themes").iterdir()
        if d.is_dir() and not d.name.startswith(".") and _has_non_os_file(d)
    )
    if on_disk != sorted(THEMES):
        missing = set(on_disk) - set(THEMES)
        extra = set(THEMES) - set(on_disk)
        if missing:
            errors.append(f"themes/ has {', '.join(sorted(missing))} but THEMES does not list them")
        if extra:
            errors.append(f"THEMES lists {', '.join(sorted(extra))} but themes/ has no such directory")

    # A query string on an asset href defeats the generator's fingerprint
    # rewrite: `styles.css?v=0.0.4` is not rewritten to
    # `styles.<hash>.css`, and the unfingerprinted name is never emitted, so
    # the reference 404s silently. IDE shipped exactly this on all three of
    # its assets -- no stylesheet and no JavaScript at all -- and it was
    # invisible because a missing stylesheet still renders a readable page.
    for theme_dir in sorted(d for d in (root / "themes").iterdir() if d.is_dir()):
        layouts = theme_dir / "_layouts"
        if not layouts.is_dir():
            continue
        for html in sorted(layouts.glob("*.html")):
            text = html.read_text(encoding="utf-8")
            for ref in re.findall(r'(?:src|href)="([^"]*\.(?:css|js))\?[^"]*"', text):
                errors.append(
                    f"{theme_dir.name}/_layouts/{html.name}: "
                    f'"{ref}" carries a query string; that blocks asset '
                    "fingerprinting and the reference will 404"
                )

    # The landing page is generated by ssg from showcase/content/index.md
    # using the Apex theme, so the source of truth for these claims is that
    # content file -- not a hand-authored public_index.html, which was
    # removed. That file was a second, ungenerated copy of the same page: it
    # drifted to "Eight themes" with nine on disk, and a third-party CSS
    # framework was once pasted over its styles without any gate noticing,
    # precisely because nothing about it was generated.
    index = root / "showcase" / "content" / "index.md"
    if index.is_file():
        html = index.read_text(encoding="utf-8")
        for name in on_disk:
            # The card links to the demo; that is what makes it reachable.
            if f'href="{name}/"' not in html:
                errors.append(
                    f"showcase/content/index.md has no card linking to {name}/"
                )
    else:
        errors.append("showcase/content/index.md is missing")

    # The count and the roll-call in the showcase copy are claims about how
    # many themes exist, and nothing checked them. They had been wrong for
    # three additions: the page said "five themes" with eight on disk, and
    # its JSON-LD still said "Four themes ... Apex, Atlas, Kinetic and
    # Velocity". Both read as deliberate, which is what makes prose claims
    # about state worth gating.
    if index.is_file():
        html = index.read_text(encoding="utf-8")
        words = {
            1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six",
            7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven",
            12: "twelve",
        }
        expected = words.get(len(on_disk))
        if expected:
            lowered = html.lower()
            for n, word in words.items():
                if n == len(on_disk):
                    continue
                # Only count it as a claim when it sits next to "theme".
                for phrase in (f"{word} themes", f"{word} gated themes"):
                    if phrase in lowered:
                        errors.append(
                            f'showcase/content/index.md says "{phrase}" but themes/ '
                            f"holds {len(on_disk)}"
                        )
            if f"{expected} themes" not in lowered:
                errors.append(
                    f'showcase/content/index.md never says "{expected} themes"; '
                    f"themes/ holds {len(on_disk)}"
                )
        # Every theme must be named, not merely linked: the enumerations in
        # the title, description and lead are where a new theme goes missing.
        for name in on_disk:
            # The name a reader sees is the manifest's display_name when it
            # declares one (a brand may be lower-case), else the folder name
            # capitalised, as every other theme is shown.
            try:
                shown = json.loads((root / "themes" / name / "theme.json").read_text()).get("display_name") or name.capitalize()
            except (OSError, ValueError):
                shown = name.capitalize()
            if shown not in html:
                errors.append(f"showcase/content/index.md never names {shown}")
            # The eyebrow is what tells a reader what a theme is for before
            # they read the description, so it has to agree with the manifest
            # rather than being typed independently.
            tj = root / "themes" / name / "theme.json"
            if tj.is_file():
                try:
                    cat = json.loads(tj.read_text()).get("category")
                except (OSError, ValueError):
                    cat = None
                if cat:
                    # Matched on the pair, not on exact whitespace: the
                    # cards are authored in showcase/content/index.md and
                    # re-indented there.
                    eyebrow = f'<p class="eyebrow">{cat}</p>'
                    heading = f'<h3>{shown}</h3>'
                    # Every occurrence, not the first: several themes share a
                    # category, so the first match is usually another card's.
                    found = False
                    pos = html.find(eyebrow)
                    while pos != -1:
                        if heading in html[pos:pos + 400]:
                            found = True
                            break
                        pos = html.find(eyebrow, pos + 1)
                    if not found:
                        errors.append(
                            f"showcase/content/index.md: {shown} "
                            f"card does not show its category {cat!r}"
                        )

    # The headline figures must stay generated. Typing one back in is easy,
    # reads as deliberate, and is exactly how 136 and 6.9 KB survived next to
    # a sentence promising the numbers came from gates.
    # The facts live in the showcase *layout*, not the content file: they are
    # page furniture rendered around the content, and scripts/facts.py fills
    # them in the built page.
    layout = root / "showcase" / "layout" / "index.html"
    if layout.is_file():
        html = layout.read_text(encoding="utf-8")
        # Matched on the `data-fact` attributes rather than on the class of
        # the box that holds them. The check used to look for a `<div
        # class="grid">`, which tied a claim about *generated numbers* to one
        # particular piece of layout: redesigning the landing page into a
        # carousel failed this gate while every number was still a
        # placeholder. What matters is that no value is typed here.
        # Comments first: the layout documents the contract by quoting
        # `<b data-fact="KEY">…</b>` in prose, and scanning the raw file
        # reported that example as a typed value.
        markup = re.sub(r"<!--.*?-->", "", html, flags=re.DOTALL)
        entries = re.findall(r"<b([^>]*data-fact=[^>]*)>([^<]*)</b>", markup)
        if not entries:
            errors.append(
                "showcase/layout/index.html declares no data-fact entries; "
                "scripts/facts.py has nothing to fill"
            )
        for _attrs, value in entries:
            if value.strip() not in ("", "\u2014", "-"):
                errors.append(
                    f'showcase/layout/index.html: facts list has a typed value '
                    f'"{value.strip()}"; leave the placeholder so '
                    "scripts/facts.py fills it"
                )
        for stray in re.findall(r"<b(?![^>]*data-fact=)[^>]*>([^<]*)</b>", markup):
            if stray.strip():
                errors.append(
                    "showcase/layout/index.html: a bold value without "
                    f'data-fact ("{stray.strip()}") would ship as typed'
                )

    # The gallery is a site in its own right, not fragments overlaid onto one
    # of the distributable themes during the build. Requiring the complete
    # template here prevents the root from silently falling back to another
    # site's base, header, footer or assets.
    showcase_layout = root / "showcase" / "layout"
    required_showcase_files = {
        "base.html",
        "index.html",
        "404.html",
        "header.html",
        "footer.html",
        "skeletonic.min.css",
        "styles.css",
        "showcase.css",
        "theme-init.js",
        "main.js",
        "showcase.js",
    }
    for required in sorted(required_showcase_files):
        if not (showcase_layout / required).is_file():
            errors.append(f"showcase/layout/{required} is missing")

    # Keep the standalone footer on the same exact attribution as every
    # distributable theme; otherwise the root can drift while all theme
    # footer gates remain green.
    showcase_footer = showcase_layout / "footer.html"
    if showcase_footer.is_file():
        footer_text = showcase_footer.read_text(encoding="utf-8")
        if footer_text.count(SHOWCASE_CREDIT_MARKUP) != 1:
            errors.append(
                "showcase/layout/footer.html must contain the exact linked "
                "SSG and Skeletonic CSS credit once"
            )
    else:
        errors.append("showcase/layout/footer.html is missing")

    readme = root / "README.md"
    if readme.is_file():
        text = readme.read_text(encoding="utf-8")
        for name in on_disk:
            if f"themes/{name}/" not in text:
                errors.append(f"README.md does not list the {name} theme")
    else:
        errors.append("README.md is missing")

    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    all_errors: list[str] = []

    for name in THEMES:
        all_errors.extend(check_theme(root, name))
        all_errors.extend(check_head_comments(root / "themes" / name, name))

    all_errors.extend(check_registration(root))
    # Every card, README row, llms.txt entry and theme.toml from theme.json.
    all_errors.extend(gallery_cards.check(root))
    all_errors.extend(tracked_junk(root))
    all_errors.extend(check_legacy_redirects(root))
    all_errors.extend(check_retired_redirects(root))
    # Every bilingual theme carries the shared language selector unchanged.
    all_errors.extend(lang_switch.check(root / "themes"))
    # English and French only, page for page (LANG_PENDING aside).
    all_errors.extend(lang_pairs.check(root / "themes", THEMES))
    # One type family everywhere: the Skeletonic system and mono stacks.
    all_errors.extend(font_stack.check(root / "themes", THEMES))
    # The gallery itself, which links to every demo, in the same family.
    all_errors.extend(font_stack.check_theme(root / "showcase", "showcase"))

    if all_errors:
        print(f"validate: {len(all_errors)} failure(s)\n")
        for e in all_errors:
            print(f"  FAIL  {e}")
        return 1

    print(f"validate: {len(THEMES)} themes pass structural checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
