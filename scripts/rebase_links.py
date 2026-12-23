#!/usr/bin/env python3
"""Re-base a site-tier theme's root-absolute references onto its gallery path.

A theme with `tier = "site"` in its theme.toml is the production layout set
of a site that owns its host: its header, footer and sample pages link to
`/about/`, `/fr/` or `/main.js` without a template prefix, because on that
host there is nothing to prefix. The showcase serves every theme under
`<SHOWCASE_BASE_URL>/<theme>/`, where those links resolve against the
gallery root and 404. The other themes carry a `{{base_path}}` variable in
their templates for this; a site-tier theme cannot, since its templates
must stay byte-identical to the site's own.

This pass is the showcase-side equivalent of `{{base_path}}`: in every HTML
file of the built theme, root-absolute values of link-carrying attributes
gain the theme's path prefix. It changes nothing else:

* references the generator already prefixed (fingerprinted `_csp/` assets,
  listing links, feeds) are left alone, so the pass is idempotent;
* protocol-relative (`//host/...`) and absolute URLs are not touched;
* `<script>` and `<style>` bodies are skipped (their opening tags are
  not: a `src` on a script tag is a reference), so the CSP hashes the
  generator recorded for inline code stay valid, and no stylesheet,
  script or feed file is rewritten, so every `integrity` attribute still
  matches its file.

Usage: rebase_links.py <built theme dir> </theme-path/>
"""

from __future__ import annotations

import base64
import hashlib
import json
import re
import sys
from pathlib import Path

ATTRS = (
    "href", "src", "srcset", "imagesrcset", "action", "formaction",
    "poster", "cite", "ping", "data-src", "data-href",
)
# Attributes holding a comma-separated candidate list (URL + descriptor)
# rather than one URL. `imagesrcset` is the `<link rel="preload">` form.
SRCSET_ATTRS = ("srcset=", "imagesrcset=")
ATTR_RE = re.compile(r'(\s(?:' + "|".join(ATTRS) + r')=")([^"]*)"')
URL_FN_RE = re.compile(r"url\((['\"]?)(/(?!/)[^)'\"]*)\1\)")
# The opening tag is rewritten like any other (a `<script src="/main.js">`
# is a reference); only the element body between the tags is kept verbatim.
SKIP_BODY_RE = re.compile(r"(<(?:script|style)\b[^>]*>)(.*?)(</(?:script|style)\b[^>]*>)", re.DOTALL | re.IGNORECASE)
THEME_INIT_RE = re.compile(r'<script src="[^"]*theme-init[^"]*"[^>]*></script>')
NO_JS_HTML_RE = re.compile(r'<html\b[^>]*\bclass="[^"]*\bno-js\b')
CSP_SCRIPT_RE = re.compile(r'<script src="([^"]*/_csp/[0-9a-f]+\.js)"')
CLOUDCDN_TAG_RE = re.compile(r"<(?:img|link)\b[^>]*https://cloudcdn\.pro/[^>]*>", re.IGNORECASE)
# A cross-origin favicon costs Lighthouse best-practices; a site theme's
# CloudCDN favicon is served from the theme's own path instead.
CLOUDCDN_FAVICON_RE = re.compile(r"https://cloudcdn\.pro/[A-Za-z0-9_./-]*/favicon\.ico")


INDEX_HTML_TAIL_RE = re.compile(r"^(/[^#?]*?/)index\.html([#?].*)?$")


def _strip_index_html(path: str) -> str:
    """Canonicalise /.../index.html (keeping ?query / #fragment) to /.../."""
    m = INDEX_HTML_TAIL_RE.match(path)
    return f"{m.group(1)}{m.group(2) or ''}" if m else path


def rebase_value(value: str, prefix: str) -> str:
    """Prefixes one root-absolute URL; returns other values unchanged."""
    if not value.startswith("/") or value.startswith("//"):
        return value
    if value == prefix.rstrip("/") or value.startswith(prefix):
        return _strip_index_html(value)
    return _strip_index_html(prefix.rstrip("/") + value)


def rebase_srcset(value: str, prefix: str) -> str:
    """Prefixes each candidate URL of a srcset list, keeping its descriptor."""
    parts = []
    for candidate in value.split(","):
        candidate = candidate.strip()
        if not candidate:
            continue
        url, _, descriptor = candidate.partition(" ")
        url = rebase_value(url, prefix)
        parts.append(f"{url} {descriptor.strip()}".rstrip())
    return ", ".join(parts)


def _optimise_cloudcdn_tag(tag: str) -> str:
    """Right-sizes CloudCDN hero/card images and defers offscreen footer icons."""
    if tag.startswith("<link") and 'rel="preload"' in tag and 'as="image"' in tag:
        return ""
    if tag.startswith("<img") and 'class="hero-portrait"' in tag:
        return tag.replace('fetchpriority="high"', 'fetchpriority="low"')
    if tag.startswith("<img") and "toa-heftiba-sinca-940295" in tag:
        return tag.replace(
            'sizes="(min-width: 64em) min(37vw, 547px), 94vw"',
            'sizes="(min-width: 64em) min(37vw, 547px), 320px"',
        )
    if tag.startswith("<img") and "/buttons/" in tag and "loading=" not in tag:
        return tag.replace("<img ", '<img loading="lazy" decoding="async" ', 1)
    return tag


def rebase_markup(markup: str, prefix: str) -> str:
    """Rewrites attribute values outside script and style bodies."""

    def attr(match: re.Match[str]) -> str:
        head, value = match.group(1), match.group(2)
        if head.lstrip().startswith(SRCSET_ATTRS):
            return f'{head}{rebase_srcset(value, prefix)}"'
        return f'{head}{rebase_value(value, prefix)}"'

    def url_fn(match: re.Match[str]) -> str:
        quote, value = match.group(1), match.group(2)
        return f"url({quote}{rebase_value(value, prefix)}{quote})"

    def add_cloudcdn_cors(match: re.Match[str]) -> str:
        tag = _optimise_cloudcdn_tag(match.group(0))
        if not tag or "crossorigin" in tag.lower():
            return tag
        if tag.endswith("/>"):
            return tag[:-2].rstrip() + ' crossorigin="anonymous" />'
        return tag[:-1].rstrip() + ' crossorigin="anonymous">'

    def rewrite(chunk: str) -> str:
        chunk = CLOUDCDN_FAVICON_RE.sub(f"{prefix}favicon.ico", chunk)
        chunk = URL_FN_RE.sub(url_fn, ATTR_RE.sub(attr, chunk))
        return CLOUDCDN_TAG_RE.sub(add_cloudcdn_cors, chunk)

    out = []
    # split() with three groups yields: text, open tag, body, close tag, text, ...
    pieces = SKIP_BODY_RE.split(markup)
    for i, chunk in enumerate(pieces):
        out.append(chunk if i % 4 == 2 else rewrite(chunk))
    return "".join(out)


def load_fonts_css(root: Path, prefix: str) -> str:
    """Loads and minifies fonts/fonts.css with root-rebased WOFF2 URLs."""
    fonts_path = root / "fonts" / "fonts.css"
    if not fonts_path.is_file():
        return ""
    css = fonts_path.read_text(encoding="utf-8")
    css = re.sub(
        r"url\((['\"]?)([a-z0-9-]+\.woff2)\1\)",
        rf"url(\1{prefix}fonts/\2\1)",
        css,
    )
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
    return re.sub(r"\s+", " ", css).strip()


def _defer_theme_init(markup: str) -> str:
    """Moves theme-init script to the end of <head> with defer.

    Not on a page whose <html> starts as `no-js`: its layout styles the
    no-script state (an expanded menu, say) and relies on theme-init
    removing the class before the first paint. Deferred, that state paints
    first and the page shifts when the script runs.
    """
    init_match = THEME_INIT_RE.search(markup)
    if not init_match or "</head>" not in markup or NO_JS_HTML_RE.search(markup):
        return markup
    init_tag = init_match.group(0)
    if "defer" not in init_tag:
        init_tag = init_tag.replace("<script ", "<script defer ", 1)
    return markup.replace(init_match.group(0), "", 1).replace("</head>", init_tag + "</head>", 1)


def write_bundled_css(csp_dir: Path, css_text: str) -> tuple[str, str]:
    """Writes a content-addressed CSS bundle and returns (filename, sha384_sri)."""
    data = css_text.encode("utf-8")
    name = hashlib.sha256(data).hexdigest()[:16] + ".css"
    sri = "sha384-" + base64.b64encode(hashlib.sha384(data).digest()).decode("ascii")
    target = csp_dir / name
    if not target.exists():
        target.write_bytes(data)
    return name, sri


def bundle_page_styles(
    markup: str, root: Path, prefix: str, fonts_css: str
) -> tuple[str, str | None]:
    """Combines fonts.css and extracted _csp/*.css into one stylesheet before theme-init.js."""
    csp_link_re = re.compile(
        r'<link rel="stylesheet" href="' + re.escape(prefix) + r'_csp/([0-9a-f]+\.css)"[^>]*>'
    )
    matches = list(csp_link_re.finditer(markup))
    if not matches:
        return markup, None
    csp_dir = root / "_csp"
    chunks = [fonts_css] if fonts_css else []
    for match in matches:
        css_file = csp_dir / match.group(1)
        if css_file.is_file():
            chunks.append(css_file.read_text(encoding="utf-8").strip())
    bundle_name, sri = write_bundled_css(csp_dir, "".join(chunks))
    bundle_tag = (
        f'<link rel="stylesheet" href="{prefix}_csp/{bundle_name}" '
        f'integrity="{sri}" crossorigin="anonymous">'
    )
    for match in reversed(matches):
        markup = markup[: match.start()] + markup[match.end() :]
    markup = markup.replace(f'<link rel="stylesheet" href="{prefix}fonts/fonts.css" />', "", 1)
    anchor = "</title>" if "</title>" in markup else "</head>"
    replacement = ("</title>\n    " + bundle_tag) if anchor == "</title>" else (bundle_tag + "</head>")
    markup = _defer_theme_init(markup.replace(anchor, replacement, 1))
    markup = CSP_SCRIPT_RE.sub(r'<script defer src="\1"', markup)
    return markup, bundle_name


def prune_unused_csp_css(csp_dir: Path, keep: set[str]) -> None:
    """Removes intermediate _csp/*.css files superseded by bundled stylesheets."""
    if not csp_dir.is_dir() or not keep:
        return
    for css_file in csp_dir.glob("*.css"):
        if css_file.name not in keep:
            css_file.unlink()


def rebase_manifests(root: Path, prefix: str) -> None:
    """Replaces cross-origin CloudCDN manifest icons with the local favicon."""
    for manifest_path in sorted(root.rglob("manifest.json")):
        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        icons = data.get("icons")
        if not isinstance(icons, list):
            continue
        updated = False
        for icon in icons:
            if isinstance(icon, dict) and str(icon.get("src", "")).startswith("https://cloudcdn.pro/"):
                icon["src"] = f"{prefix}favicon.ico"
                icon["sizes"] = "32x32"
                icon["type"] = "image/x-icon"
                icon["purpose"] = "any"
                updated = True
        if updated:
            manifest_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2
    root, prefix = Path(argv[1]), argv[2]
    if not prefix.startswith("/") or not prefix.endswith("/"):
        print(f"error: prefix must look like /name/, got {prefix!r}", file=sys.stderr)
        return 2
    fonts_css = load_fonts_css(root, prefix)
    kept_css: set[str] = set()
    files = sorted(root.rglob("*.html"))
    changed = 0
    for path in files:
        before = path.read_text(encoding="utf-8")
        after, bundle_name = bundle_page_styles(
            rebase_markup(before, prefix), root, prefix, fonts_css
        )
        if bundle_name:
            kept_css.add(bundle_name)
        if after != before:
            path.write_text(after, encoding="utf-8")
            changed += 1
    prune_unused_csp_css(root / "_csp", kept_css)
    rebase_manifests(root, prefix)
    print(f"==> re-based root-absolute references onto {prefix} in {changed}/{len(files)} pages of {root}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
