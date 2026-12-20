#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Every theme in English and French, page for page, and nothing else.

The suite ships two languages: English (en-GB, the default, at /<theme>/)
and French (fr-FR, at /<theme>/fr/). A theme passes when its ssg.toml
declares exactly those two locales, every content page names a
`translation_key` that resolves once in each language, no page or
directory is in a third language, and no layout advertises a third one
through hreflang. Themes had drifted the other way: a German hreflang left
in one layout, a 404 with no French twin, locale menus for languages with
no pages behind them.

Run from validate.py; `check(themes_dir, names)` returns failures.
"""
from __future__ import annotations

import itertools
import re
import tomllib
from pathlib import Path

LOCALES = ("en", "fr")
# Themes another stream is translating or trimming right now. The lead
# empties this set after merging those branches; nothing may be added.
LANG_PENDING = frozenset({
    "academic", "payments", "club", "opensource", "accounting", "data",
    "specification", "platform", "planner", "font", "security",
})

# Directory names that are language codes: BCP 47 primary tags, optionally
# with a region or script, as the themes used them (de, pt-br, zh-hans).
LOCALE_DIR_RE = re.compile(r"^[a-z]{2,3}(?:-[a-z]{2,4})?$")
# Two-letter words that are content folders, not languages.
NOT_LOCALES = frozenset({"q"})
HREFLANG_RE = re.compile(r'hreflang\s*=\s*"([^"{}]+)"', re.IGNORECASE)
FIELD_RE = re.compile(r'^(language|lang|translation_key)\s*:\s*["\']?([^"\'\n]*)["\']?\s*$', re.MULTILINE)


def front_matter(path: Path) -> dict[str, str] | None:
    """`language`, `lang` and `translation_key` from YAML front matter."""
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    return {key: value.strip() for key, value in FIELD_RE.findall(text[3:end])}


def config_errors(theme: Path, name: str) -> list[str]:
    """The ssg.toml must declare exactly English and French, English first."""
    try:
        data = tomllib.loads((theme / "ssg.toml").read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as error:
        return [f"{name}: ssg.toml unreadable ({error})"]
    i18n = data.get("i18n")
    if not isinstance(i18n, dict):
        return [f"{name}: ssg.toml has no [i18n] section declaring en and fr"]
    locales = [str(item) for item in i18n.get("locales", [])]
    errors = []
    if sorted(locales) != sorted(LOCALES):
        errors.append(f"{name}: [i18n] locales are {locales}; English and French only")
    if str(i18n.get("default_locale", "")) != "en":
        errors.append(f"{name}: [i18n] default_locale must be en")
    return errors


def page_locale(rel: Path) -> str:
    return "fr" if len(rel.parts) > 1 and rel.parts[0] == "fr" else "en"


def is_third_language(folder: str) -> bool:
    return folder not in LOCALES and folder not in NOT_LOCALES and bool(LOCALE_DIR_RE.match(folder))


def folder_errors(content: Path, name: str) -> list[str]:
    """Top-level content folders named for a third language."""
    return [
        f"{name}: content/{folder.name}/ is a third language; English and French only"
        for folder in sorted(content.iterdir())
        if folder.is_dir() and is_third_language(folder.name)
    ]


def collect_keys(content: Path, name: str, errors: list[str]) -> dict[str, dict[str, list[str]]]:
    """translation_key -> locale -> pages, noting pages that cannot pair."""
    keys: dict[str, dict[str, list[str]]] = {}
    for md in sorted(content.rglob("*.md")):
        rel = md.relative_to(content)
        if len(rel.parts) > 1 and is_third_language(rel.parts[0]):
            continue  # reported once, as its folder
        locale = page_locale(rel)
        fm = front_matter(md) or {}
        language = fm.get("language") or fm.get("lang") or ""
        if language and language.split("-")[0].lower() != locale:
            errors.append(f"{name}: content/{rel} declares language {language}; expected {locale}")
        key = fm.get("translation_key", "")
        if key:
            keys.setdefault(key, {}).setdefault(locale, []).append(str(rel))
        else:
            errors.append(f"{name}: content/{rel} has no translation_key to pair it across en and fr")
    return keys


def pairing_errors(keys: dict[str, dict[str, list[str]]], name: str) -> list[str]:
    """Keys missing a language, or claimed twice in one."""
    errors = []
    for key, found in sorted(keys.items()):
        for locale, label in (("en", "English"), ("fr", "French")):
            pages = found.get(locale, [])
            if not pages:
                other = next(iter(found.values()))[0]
                errors.append(f"{name}: translation_key {key!r} ({other}) has no {label} page")
            elif len(pages) > 1:
                errors.append(f"{name}: translation_key {key!r} is used by {', '.join(pages)}")
    return errors


def content_errors(theme: Path, name: str) -> list[str]:
    """Pages in a third language, and keys missing a language."""
    content = theme / "content"
    if not content.is_dir():
        return [f"{name}: no content/ directory"]
    errors = folder_errors(content, name)
    keys = collect_keys(content, name, errors)
    return errors + pairing_errors(keys, name)


def layout_errors(theme: Path, name: str) -> list[str]:
    """hreflang alternates for a language the theme does not ship."""
    errors = []
    for path in sorted((theme / "_layouts").rglob("*.html")):
        for value in HREFLANG_RE.findall(path.read_text(encoding="utf-8", errors="replace")):
            if value.lower() != "x-default" and value.split("-")[0].lower() not in LOCALES:
                errors.append(f"{name}: _layouts/{path.relative_to(theme / '_layouts')} declares hreflang {value}")
    return errors


def check_theme(theme: Path, name: str) -> list[str]:
    return config_errors(theme, name) + content_errors(theme, name) + layout_errors(theme, name)


def check(themes_dir: Path, names, pending=LANG_PENDING) -> list[str]:
    """Language failures for every named theme not pending its pass."""
    return list(itertools.chain.from_iterable(
        check_theme(themes_dir / name, name)
        for name in names
        if name not in pending and (themes_dir / name).is_dir()
    ))
