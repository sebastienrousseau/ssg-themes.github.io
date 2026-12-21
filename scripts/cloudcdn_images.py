#!/usr/bin/env python3
"""Verify that every theme uses raster imagery and its mark from the local CloudCDN repo.

Registry screenshots and thumbnails are excluded: they are generated from the
local theme builds and are not source photography. Set CLOUDCDN_ROOT to use a
checkout outside the standard ~/Code/Public/JavaScript/cloudcdn.pro location.
"""

from __future__ import annotations

import hashlib
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

import lang_switch

REPO = Path(__file__).resolve().parents[1]
THEMES = REPO / "themes"
DEFAULT_CDN = REPO.parents[1] / "JavaScript" / "cloudcdn.pro"
CDN = Path(os.environ.get("CLOUDCDN_ROOT", DEFAULT_CDN)).expanduser().resolve()
RASTER_EXTENSIONS = {".avif", ".gif", ".jpeg", ".jpg", ".png", ".webp"}
GENERATED_PREVIEWS = {"screenshot.png", "screenshot.webp", "tn.png", "tn.webp",
                      # The rung the gallery cards render, derived from
                      # screenshot.png by scripts/screenshots.sh.
                      "card.webp"}
# A local size rung derived from a CloudCDN master: `coat-768.webp` and the
# art-directed `coat-m768.webp` both come from `coat.webp`. The suite encodes
# its own ladder to a fixed bits-per-pixel budget, so these cannot be
# byte-identical upstream. What still has to hold is provenance: the master
# they derive from must itself match CloudCDN exactly, which is checked below.
# `coat-768`, the art-directed `coat-m768` and the desktop crop
# `portrait-d768` are all rungs of one family.
VARIANT = re.compile(r"^(?P<stem>.+?)-[a-z]?\d+$")
REFERENCE_EXTENSIONS = {".css", ".html", ".js", ".json", ".md", ".styl", ".toml"}


# Themes that render exclusively with inline SVG diagrams and carry no
# raster photography. IDE and App draw their product shots in HTML and CSS;
# Generator's only visuals are its live tool, a code panel and dice. AI,
# Banking, Docs, Font, Science and Security draw every figure in SVG and CSS
# since their wave-4 redesigns. Research draws its Fold texture in CSS and
# its hero visual is a citation card in HTML.
VECTOR_ONLY_THEMES = {"dashboard", "consulting", "ide", "app", "generator",
                      "ai", "banking", "docs", "font", "research", "science",
                      "security"}

# Every theme's header mark and favicon are its beonux mark, whose masters
# live on CloudCDN under clients/beonux-icons/v1/ssg-themes/. A theme ships
# byte-identical copies in assets/marks/ and inlines the symbolic drawing,
# minus its <title>, in its header. Themes still being wired by their own
# design pass are listed here; the set must end empty.
MARKS_DIR = Path("assets") / "marks"
MARKS_PENDING: frozenset[str] = frozenset()
TITLE_RE = re.compile(rb"<title>[^<]*</title>")

# The language selector every bilingual theme shares (scripts/lang_switch.py)
# inlines the beonux `language` glyph and the round beonux flags in
# `_layouts/partials/lang-switch.html`, so no image request leaves the
# theme's origin. Each inlined copy must equal its master under
# clients/beonux-icons/v1/ (glyphs/, flags/) after the same normalisation
# as the header mark: the file minus its <title>. A flag whose master is
# not on CloudCDN yet is listed here and passes until the release lands;
# once it is published the check fails until it is removed from the set.
# The set must end empty.
FLAGS_PENDING: frozenset[str] = frozenset()
BEONUX = Path("clients") / "beonux-icons" / "v1"


# Every theme loads its photography and video straight from CloudCDN,
# e.g. https://cloudcdn.pro/stocks/images/x-640.webp. A
# client asset is served without its `clients/` prefix, so a URL path
# resolves to either <cdn>/<path> or <cdn>/clients/<path>.
CDN_URL = re.compile(
    rb"https://cloudcdn\.pro/([A-Za-z0-9_./-]+?\.(?:avif|gif|ico|jpe?g|mp4|png|webm|webp))\b"
)


def cdn_url_rasters(theme_root: Path, cdn: Path) -> tuple[set[str], set[str]]:
    """Return the CloudCDN raster URL paths a theme uses, split by presence."""
    found: set[str] = set()
    missing: set[str] = set()
    for source in theme_root.rglob("*"):
        if not source.is_file() or source.suffix.lower() not in REFERENCE_EXTENSIONS:
            continue
        try:
            data = source.read_bytes()
        except OSError:
            continue
        for match in CDN_URL.finditer(data):
            rel = match.group(1).decode()
            exists = (cdn / rel).is_file() or (cdn / "clients" / rel).is_file()
            (found if exists else missing).add(rel)
    return found, missing


# The owner's rule: every image and video a page shows is served from
# cloudcdn.pro, never from the site's own origin or any other host. There
# is no exception for photographs, social cards, screenshots or favicons.
# This reads what the built site actually loads: HTML attributes that
# fetch media, CSS url() in stylesheets, <style> blocks and style
# attributes, and the strings of JSON-LD. Text in code samples and plain
# links to a file are not loads, and SVG and data: URIs are not rasters.
MEDIA_HOST = "cloudcdn.pro"
MEDIA_EXTENSIONS = RASTER_EXTENSIONS | {".bmp", ".ico", ".m4v", ".mov", ".mp4",
                                        ".ogv", ".webm"}
FETCH_ATTRS = {"src", "poster", "data"}
SRCSET_ATTRS = {"srcset", "imagesrcset"}
CSS_URL = re.compile(r"""url\(\s*['"]?([^'")]+?)['"]?\s*\)""")
JSON_STRING = re.compile(r'"((?:[^"\\]|\\.)*)"')


def is_media(url: str) -> bool:
    path = urlsplit(url.strip()).path
    return Path(path).suffix.lower() in MEDIA_EXTENSIONS


def off_cdn(url: str) -> bool:
    """True when a media URL is not served by cloudcdn.pro."""
    parts = urlsplit(url.strip())
    if parts.scheme in {"data", "blob"}:
        return False
    return not (parts.scheme == "https" and parts.hostname == MEDIA_HOST)


def srcset_urls(value: str) -> list[str]:
    return [chunk.split()[0] for chunk in value.split(",") if chunk.split()]


def attr_urls(tag: str, attrs: dict[str, str]) -> list[str]:
    """Media URLs a start tag makes the browser fetch."""
    urls = [attrs[name] for name in FETCH_ATTRS & attrs.keys()]
    for name in SRCSET_ATTRS & attrs.keys():
        urls.extend(srcset_urls(attrs[name]))
    if tag in {"link", "meta"}:
        urls.extend(attrs[name] for name in ("href", "content") if name in attrs)
    urls.extend(CSS_URL.findall(attrs.get("style", "")))
    return urls


class MediaRefs(HTMLParser):
    """Collect every media URL an HTML page loads."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.urls: list[str] = []
        self.mode = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {name: value or "" for name, value in attrs}
        self.urls.extend(attr_urls(tag, values))
        kind = values.get("type", "")
        self.mode = "css" if tag == "style" else (
            "json" if tag == "script" and kind.endswith("json") else "")

    def handle_endtag(self, tag: str) -> None:
        self.mode = ""

    def handle_data(self, data: str) -> None:
        if self.mode == "css":
            self.urls.extend(CSS_URL.findall(data))
        elif self.mode == "json":
            self.urls.extend(JSON_STRING.findall(data))


def page_media(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix == ".css":
        return CSS_URL.findall(text)
    parser = MediaRefs()
    parser.feed(text)
    return parser.urls


def off_cdn_media(public: Path) -> list[tuple[Path, str]]:
    """Every (file, url) where a built page or stylesheet loads media off CloudCDN."""
    found: list[tuple[Path, str]] = []
    for path in sorted(public.rglob("*")):
        if not path.is_file() or path.suffix not in {".html", ".css"}:
            continue
        found.extend((path, url) for url in page_media(path)
                     if is_media(url) and off_cdn(url))
    return found


def report_off_cdn(public: Path) -> int:
    """Print every off-CloudCDN media load in the build; return the count."""
    found = off_cdn_media(public)
    for url in sorted({url for _, url in found}):
        pages = sorted({str(path.relative_to(public)) for path, u in found if u == url})
        print(f"OFF CLOUDCDN  {url}  ({len(pages)} file(s), e.g. {pages[0]})")
    return len(found)


def check_build(public: Path, cdn: Path) -> bool:
    """Print the build's media faults; True when there is any."""
    if not public.is_dir():
        print(f"cloudcdn-images: FAIL — no build at {public}; run `make build` first",
              file=sys.stderr)
        return True
    unpublished = missing_cdn_urls(public, cdn)
    for rel in sorted(unpublished):
        print(f"NOT ON CLOUDCDN  build: https://cloudcdn.pro/{rel}")
    off_cdn_loads = report_off_cdn(public)
    if unpublished:
        print(f"cloudcdn-images: FAIL — {len(unpublished)} CloudCDN URL(s) in the build are "
              "not in the checkout (scripts/cdn_previews.py export <checkout>)",
              file=sys.stderr)
    if off_cdn_loads:
        print(f"cloudcdn-images: FAIL — {off_cdn_loads} image or video load(s) in the "
              "build are not served from cloudcdn.pro", file=sys.stderr)
    return bool(unpublished or off_cdn_loads)


def missing_cdn_urls(public: Path, cdn: Path) -> set[str]:
    """CloudCDN media paths the built pages load that the checkout lacks."""
    missing: set[str] = set()
    for page in public.rglob("*"):
        if page.is_file() and page.suffix in {".html", ".css"}:
            for match in CDN_URL.finditer(page.read_bytes()):
                rel = match.group(1).decode()
                if not ((cdn / rel).is_file() or (cdn / "clients" / rel).is_file()):
                    missing.add(rel)
    return missing


def has_client_logo_master(theme: str, stem: str) -> bool:
    """Return True when a site theme's `logo-<client>` rung traces to CloudCDN."""
    if not stem.startswith("logo-"):
        return False
    client = stem.removeprefix("logo-")
    logos = CDN / "clients" / theme / "v1" / "logos"
    return any((logos / f"{client}{ext}").is_file() for ext in RASTER_EXTENSIONS)


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def rasters(root: Path):
    return sorted(
        path
        for path in root.rglob("*")
        if path.is_file() and path.suffix.lower() in RASTER_EXTENSIONS
    )


def is_referenced(asset: Path, theme_root: Path) -> bool:
    """Return whether a theme source file references an image by filename."""
    needle = asset.name.encode()
    for source in theme_root.rglob("*"):
        if not source.is_file() or source.suffix.lower() not in REFERENCE_EXTENSIONS:
            continue
        try:
            if needle in source.read_bytes():
                return True
        except OSError:
            continue
    return False


def inline_mark(symbolic: bytes) -> bytes:
    """Return the header copy of a symbolic mark: the file without its title."""
    return TITLE_RE.sub(b"", symbolic, count=1).strip()


def layout_bytes(theme_root: Path) -> list[bytes]:
    layouts = theme_root / "_layouts"
    if not layouts.is_dir():
        return []
    return [path.read_bytes() for path in sorted(layouts.rglob("*.html"))]


def check_theme_mark(theme_root: Path) -> list[str]:
    """Return why a theme's favicon or header does not use its mark."""
    name = theme_root.name
    marks = theme_root / MARKS_DIR
    favicon = marks / f"{name}-favicon.svg"
    symbolic = marks / f"{name}-symbolic.svg"
    missing = [path.name for path in (favicon, symbolic) if not path.is_file()]
    if missing:
        return [f"{name}: missing {', '.join(missing)} in {MARKS_DIR}"]
    layouts = layout_bytes(theme_root)
    errors = []
    if not any(favicon.name.encode() in text for text in layouts):
        errors.append(f"{name}: no layout links {favicon.name} as the favicon")
    if not any(inline_mark(symbolic.read_bytes()) in text for text in layouts):
        errors.append(f"{name}: no layout inlines {symbolic.name} as the header mark")
    return errors


def check_marks(themes: Path, cdn: Path,
                pending: frozenset[str] = MARKS_PENDING) -> list[str]:
    """Return every theme-mark fault: copies off CloudCDN, or marks unwired."""
    cdn_svgs = {digest(path) for path in cdn.rglob("*.svg") if path.is_file()}
    errors: list[str] = []
    for theme_root in sorted(path for path in themes.iterdir() if path.is_dir()):
        marks = theme_root / MARKS_DIR
        copies = sorted(marks.glob("*.svg")) if marks.is_dir() else []
        errors.extend(
            f"{theme_root.name}: {MARKS_DIR / copy.name} does not match a CloudCDN master"
            for copy in copies
            if digest(copy) not in cdn_svgs
        )
        faults = check_theme_mark(theme_root)
        if theme_root.name not in pending:
            errors.extend(faults)
        elif not faults:
            errors.append(f"{theme_root.name}: wired, remove it from MARKS_PENDING")
    return errors


def check_lang_svgs(themes: Path, cdn: Path,
                    pending: frozenset[str] = FLAGS_PENDING,
                    source: str | None = None) -> list[str]:
    """Return every inlined selector SVG that does not match its CloudCDN master."""
    source = lang_switch.template() if source is None else source
    errors: list[str] = []
    published: set[str] = set()
    for theme_root in sorted(path for path in themes.iterdir() if path.is_dir()):
        partial = theme_root / lang_switch.PARTIAL
        if not partial.is_file():
            continue
        svgs = lang_switch.slot_svgs(partial.read_text(encoding="utf-8"), source)
        for slot, svg in svgs.items():
            rel = Path(lang_switch.SLOTS[slot])
            master = cdn / BEONUX / rel
            code = rel.stem if rel.parts[0] == "flags" else None
            if not master.is_file():
                if code not in pending:
                    errors.append(f"{theme_root.name}: no CloudCDN master for {rel}")
                continue
            if code in pending:
                published.add(code)
            if svg.encode("utf-8") != inline_mark(master.read_bytes()):
                errors.append(f"{theme_root.name}: inlined {rel} does not match its "
                              "CloudCDN master (re-run scripts/lang_switch.py sync)")
    errors.extend(f"flags/{code}.svg is on CloudCDN, remove {code!r} from FLAGS_PENDING"
                  for code in sorted(published))
    return errors


def report_faults(errors: list[str], tag: str, what: str) -> bool:
    """Print each fault under `tag` and a FAIL summary; True when any."""
    for error in errors:
        print(f"{tag}  {error}")
    if errors:
        print(
            f"cloudcdn-images: FAIL — {len(errors)} {what} fault(s)",
            file=sys.stderr,
        )
    return bool(errors)


def main() -> int:
    if not CDN.is_dir():
        print(f"error: CloudCDN checkout not found: {CDN}", file=sys.stderr)
        print("set CLOUDCDN_ROOT to its local path", file=sys.stderr)
        return 2

    if report_faults(check_marks(THEMES, CDN), "THEME MARK", "theme mark"):
        return 1
    if report_faults(
        check_lang_svgs(THEMES, CDN), "LANG SVG", "language-selector SVG"
    ):
        return 1

    cdn_hashes: dict[str, Path] = {}
    for source in rasters(CDN):
        cdn_hashes.setdefault(digest(source), source)

    theme_dirs = sorted(path for path in THEMES.iterdir() if path.is_dir())
    source_assets = [
        path
        for path in rasters(THEMES)
        if path.name not in GENERATED_PREVIEWS
    ]

    failures: list[Path] = []
    photographic_themes: set[str] = set()
    referenced_themes: set[str] = set()
    # Group each theme's rasters into families by stem: `coat.webp`,
    # `coat-768.webp` and the art-directed `coat-m768.webp` are one family.
    # Provenance holds when at least one member matches CloudCDN byte for
    # byte; the rest are rungs this repository encodes itself to a fixed
    # bits-per-pixel budget, so they cannot match and should not have to.
    # Some families ship no un-suffixed master at all, which is why this
    # keys on the family rather than on a bare filename.
    families: dict[tuple[str, str], list[Path]] = {}
    for asset in source_assets:
        theme = asset.relative_to(THEMES).parts[0]
        variant = VARIANT.match(asset.stem)
        stem = variant.group("stem") if variant else asset.stem
        families.setdefault((theme, stem), []).append(asset)

    for (theme, stem), members in sorted(families.items()):
        has_master = any(digest(member) in cdn_hashes for member in members)
        if not has_master and not has_client_logo_master(theme, stem):
            failures.extend(members)
            print(f"NO CLOUDCDN SOURCE  {theme}/{stem} "
                  f"({len(members)} file(s))")
            continue
        photographic_themes.add(theme)
        if any(is_referenced(member, THEMES / theme) for member in members):
            referenced_themes.add(theme)

    for theme_root in theme_dirs:
        found, missing = cdn_url_rasters(theme_root, CDN)
        for rel in sorted(missing):
            failures.append(theme_root / rel)
            print(f"NOT ON CLOUDCDN  {theme_root.name}: https://cloudcdn.pro/{rel}")
        if found:
            photographic_themes.add(theme_root.name)
            referenced_themes.add(theme_root.name)

    if failures:
        print(
            f"cloudcdn-images: FAIL — {len(failures)} raster asset(s) do not trace to CloudCDN",
            file=sys.stderr,
        )
        return 1

    if check_build(REPO / "public", CDN):
        return 1

    expected_themes = [
        path.name for path in theme_dirs if path.name not in VECTOR_ONLY_THEMES
    ]
    for label, found in (("", photographic_themes), ("referenced ", referenced_themes)):
        absent = [name for name in expected_themes if name not in found]
        if absent:
            print(f"cloudcdn-images: FAIL — themes without {label}CloudCDN imagery: "
                  + ", ".join(absent), file=sys.stderr)
            return 1

    print(
        f"cloudcdn-images: PASS — {len(source_assets)} local raster(s) and "
        f"{len(photographic_themes)} themes trace to CloudCDN, every "
        "theme references CloudCDN imagery and the build loads no image or "
        "video from anywhere else"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
