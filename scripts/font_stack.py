#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""One type family for every theme: the Skeletonic system and mono stacks.

Every theme sets its text in the platform UI face (SF Pro on Apple
devices, the system face elsewhere) and its code in the platform
monospace. Nothing is downloaded, so no theme ships a font file, an
`@font-face` rule or a family outside the two stacks. A `font-family`
(or the family part of a `font` shorthand) passes when it is one of the
two stacks, a generic sans-serif or monospace keyword, a CSS-wide
keyword, or a `var()` whose every definition resolves to one of those.

Run from validate.py; `check(themes_dir, names)` returns failures.
"""
from __future__ import annotations

import itertools
import re
from pathlib import Path

SYSTEM_STACK = (
    '-apple-system, system-ui, "SF Pro Text", "Segoe UI", Roboto, '
    '"Helvetica Neue", Arial, sans-serif'
)
MONO_STACK = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

# Themes another stream is converting right now. The lead empties this set
# once those branches have merged; nothing else may be added to it.
FONT_PENDING = frozenset({
    "academic", "accounting", "advisor", "audio",
    "docs", "opensource", "payments", "research",
})

FONT_FILE_SUFFIXES = frozenset({".woff", ".woff2", ".ttf", ".otf", ".eot"})
CORE_CSS = "skeletonic.min.css"
KEYWORDS = frozenset({
    "inherit", "initial", "unset", "revert", "revert-layer",
    "sans-serif", "monospace", "system-ui", "ui-sans-serif", "ui-monospace",
})
# System-font keywords a `font` shorthand may hold on its own.
SHORTHAND_KEYWORDS = KEYWORDS | frozenset({
    "caption", "icon", "menu", "message-box", "small-caption", "status-bar",
})
SIZE_KEYWORDS = frozenset({
    "xx-small", "x-small", "small", "medium", "large", "x-large",
    "xx-large", "xxx-large", "smaller", "larger",
})

STYLE_BLOCK_RE = re.compile(r"<style\b[^>]*>(.*?)</style>", re.DOTALL | re.IGNORECASE)
STYLE_ATTR_RE = re.compile(r"""\bstyle\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.IGNORECASE)
SVG_ATTR_RE = re.compile(r"""\bfont-family\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.IGNORECASE)
FAMILY_RE = re.compile(r"(?<![-\w])font-family\s*:\s*([^;{}<>]+)", re.IGNORECASE)
SHORTHAND_RE = re.compile(r"(?<![-\w.#])font\s*:\s*([^;{}<>]+)", re.IGNORECASE)
CUSTOM_RE = re.compile(r"(--[\w-]+)\s*:\s*([^;{}<>]+)")
VAR_RE = re.compile(r"var\(\s*(--[\w-]+)\s*(?:,\s*((?:[^()]|\([^()]*\))*))?\)")
FONT_FACE_RE = re.compile(r"@font-face\b", re.IGNORECASE)
COMMENT_RE = re.compile(r"/\*.*?\*/", re.DOTALL)
TOKEN_RE = re.compile(
    r"\"[^\"]*\"|'[^']*'|\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)|[^\s,\"'()]+|,|\s+|."
)
SIZE_RE = re.compile(r"^[-+]?\d*\.?\d+(px|r?em|%|ch|ex|vw|vh|vmin|vmax|pt|cap|lh|rlh)?$")


def split_top(value: str, sep: str) -> list[str]:
    """Split on `sep` outside quotes and parentheses (sep " " = whitespace)."""
    parts, cur = [], ""
    for token in TOKEN_RE.findall(value):
        if token == sep or (sep == " " and token.isspace()):
            parts.append(cur)
            cur = ""
        else:
            cur += token
    parts.append(cur)
    return [p.strip() for p in parts if p.strip()]


def families(value: str) -> tuple[str, ...]:
    """A family list as lowercase unquoted names."""
    return tuple(
        " ".join(name.strip("\"'").lower().split()) for name in split_top(value, ",")
    )


ALLOWED = frozenset({families(SYSTEM_STACK), families(MONO_STACK)})


def clean(value: str) -> str:
    """Drop `!important` and a dangling quote from a captured value."""
    value = re.sub(r"!\s*important", "", value, flags=re.IGNORECASE).strip()
    if value.count('"') % 2:
        value = value[: value.rindex('"')].strip()
    return value


def css_texts(path: Path) -> list[str]:
    """The CSS a file holds: all of a stylesheet, or a markup file's style."""
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix == ".css":
        return [text]
    found = STYLE_BLOCK_RE.findall(text)
    found += [a or b for a, b in STYLE_ATTR_RE.findall(text)]
    if path.suffix == ".svg":
        found += [f"font-family: {a or b};" for a, b in SVG_ATTR_RE.findall(text)]
    return found


def css_of(path: Path) -> str:
    """All the CSS a file holds, comments removed, as one text."""
    return COMMENT_RE.sub(" ", "\n".join(css_texts(path)))


def scanned(theme: Path) -> list[Path]:
    """Stylesheets, layouts and graphics anywhere, plus page content."""
    paths = []
    for path in sorted(theme.rglob("*")):
        if not path.is_file() or "node_modules" in path.parts:
            continue
        in_content = "content" in path.relative_to(theme).parts
        if path.suffix in {".css", ".html", ".svg"} or (path.suffix == ".md" and in_content):
            paths.append(path)
    return paths


def definitions(texts: list[tuple[Path, str]]) -> tuple[dict, dict]:
    """Custom properties defined by the theme, and by the Skeletonic core."""
    theme_defs: dict[str, list[str]] = {}
    core_defs: dict[str, list[str]] = {}
    for path, css in texts:
        target = core_defs if path.name == CORE_CSS else theme_defs
        for name, value in CUSTOM_RE.findall(css):
            target.setdefault(name, []).append(clean(value))
    return theme_defs, core_defs


def expand(value: str, defs: tuple[dict, dict], start: int = 0, depth: int = 0) -> list[str]:
    """Every text `value` can become once its var() references resolve.

    An undefined custom property without a fallback stays as written and
    the scan moves past it, so a later reference still resolves.
    """
    match = VAR_RE.search(value, start)
    if not match or depth > 16:
        return [value]
    name, fallback = match.group(1), match.group(2)
    options = defs[0].get(name) or defs[1].get(name)
    if not options and fallback is None:
        return expand(value, defs, match.end(), depth + 1)
    results = []
    for option in options or [fallback]:
        swapped = value[: match.start()] + option + value[match.end():]
        results.extend(expand(swapped, defs, match.start(), depth + 1))
    return list(dict.fromkeys(results))


def family_ok(value: str) -> bool:
    """One of the two stacks, or a keyword standing alone."""
    names = families(value)
    return names in ALLOWED or (len(names) == 1 and names[0] in KEYWORDS)


def is_size(token: str) -> bool:
    """A font-size (optionally /line-height) token of a `font` shorthand."""
    head = token.split("/")[0].strip().lower()
    return (
        "/" in token
        or bool(SIZE_RE.match(head))
        or head in SIZE_KEYWORDS
        or head.startswith(("calc(", "clamp(", "min(", "max("))
    )


def shorthand_family(value: str) -> str | None:
    """The family part of an expanded `font` shorthand ("" for a keyword)."""
    parts = split_top(value, ",")
    tokens = split_top(parts[0], " ") if parts else []
    if len(parts) == 1 and len(tokens) == 1 and tokens[0].lower() in SHORTHAND_KEYWORDS:
        return ""
    sizes = [i for i, token in enumerate(tokens) if is_size(token)]
    if not sizes:
        return None
    first = " ".join(tokens[sizes[-1] + 1:])
    return ", ".join([first, *parts[1:]])


def declaration_errors(css: str, defs: tuple[dict, dict]) -> list[str]:
    """The family values in `css` outside the two stacks."""
    bad = []
    for raw in FAMILY_RE.findall(css):
        value = clean(raw)
        if not all(family_ok(v) for v in expand(value, defs)):
            bad.append(f"font-family {value!r}")
    for raw in SHORTHAND_RE.findall(css):
        value = clean(raw)
        for option in expand(value, defs):
            family = shorthand_family(option)
            if family is None or (family and not family_ok(family)):
                bad.append(f"font shorthand {value!r}")
                break
    return bad


def check_theme(theme: Path, name: str) -> list[str]:
    """Font failures for one theme directory."""
    texts = [(p, css_of(p)) for p in scanned(theme)]
    defs = definitions(texts)
    errors = [
        f"{name}: {p.relative_to(theme)} ships font file (system stack only)"
        for p in sorted(theme.rglob("*"))
        if p.is_file() and p.suffix.lower() in FONT_FILE_SUFFIXES
    ]
    for path, css in texts:
        rel = path.relative_to(theme)
        if FONT_FACE_RE.search(css):
            errors.append(f"{name}: {rel} declares @font-face (system stack only)")
        errors.extend(
            f"{name}: {rel} declares {item}; use the Skeletonic system or mono stack"
            for item in dict.fromkeys(declaration_errors(css, defs))
        )
    return errors


def check(themes_dir: Path, names, pending=FONT_PENDING) -> list[str]:
    """Font failures for every named theme not pending conversion."""
    return list(itertools.chain.from_iterable(
        check_theme(themes_dir / name, name)
        for name in names
        if name not in pending and (themes_dir / name).is_dir()
    ))
