#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Write the gallery's pages: the searchable A to Z list, and one page per
theme, in English and French.

Copies showcase/content to a staging folder, fills the `<!-- gallery -->`
marker of each home page, adds themes/<slug>.md, and gives every page the
shared footer lists. The generator then builds the staging folder.

Usage:  gallery_pages.py <staging-folder> <site-url> [public]
"""
from __future__ import annotations

import json
import shutil
import sys
from html import escape
from pathlib import Path

import gallery_data
import taxonomy
import theme_shots

REPO = Path(__file__).resolve().parents[1]
MARKER = "<!-- gallery -->"
REPOSITORY = "https://github.com/sebastienrousseau/ssg-themes.github.io"
ORIGIN = "https://themes.static-site-generator.com"


def text(value: str) -> str:
    """HTML-escaped. French no-break spaces ride as entities, because the
    build's minifier turns a literal one into a plain space."""
    return escape(value, quote=True).replace("\u00a0", "&nbsp;")


MAGNIFIER = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" '
             'stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7" /><path d="m20 20-4-4" /></svg>')


class Gallery:
    """The pages of one language."""

    def __init__(self, themes: list[gallery_data.Theme], words: dict, strings: dict, locale: str) -> None:
        self.themes, self.words, self.locale = themes, words, locale
        self.say = strings[locale]
        self.home = "/" if locale == "en" else "/fr/"

    # --- names ---------------------------------------------------------------

    def label(self, kind: str, key: str) -> str:
        return self.words[kind][key][self.locale]

    def used(self, kind: str) -> list[str]:
        """The categories, tags or colours in use, A to Z in this language."""
        if kind == "colours":
            keys = {c for t in self.themes for c in t.colours}
            return sorted(keys, key=lambda k: self.say["families"][k])
        keys = {t.category for t in self.themes} if kind == "categories" else {g for t in self.themes for g in t.tags}
        return sorted(keys, key=lambda k: fold(self.label(kind, k)))

    def colour_name(self, colour: str) -> str:
        name, shade = self.say["families"][theme_shots.family(colour)], theme_shots.shade(colour)
        if not shade:
            return name
        return self.say["shaded"][shade].format(name).capitalize()

    def page(self, theme: gallery_data.Theme) -> str:
        return f"{self.home}themes/{theme.slug}/"

    def demo(self, theme: gallery_data.Theme) -> str:
        return f"/{theme.slug}/" if self.locale == "en" else f"/{theme.slug}/fr/"

    def filtered(self, kind: str, key: str) -> str:
        return f"{self.home}?{kind}={key}#themes-heading"

    # --- shared pieces -------------------------------------------------------

    def image(self, theme: gallery_data.Theme, name: str, alt: str, sizes: str, eager: bool = False) -> str:
        src, srcset, width, height = theme.picture(name)
        loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
        return (f'<img src="{src}" srcset="{srcset}" sizes="{sizes}" alt="{text(alt)}" '
                f'width="{width}" height="{height}" {loading} decoding="async" />')

    def card(self, theme: gallery_data.Theme, level: int = 3) -> str:
        name = text(theme.name)
        picture = self.image(theme, "screen", self.say["preview"].format(theme.name),
                             "(max-width: 40rem) 92vw, (max-width: 64rem) 46vw, 30vw")
        return "\n".join((
            (f'<article class="card" data-tile-id="{theme.slug}" data-category="{theme.category}" '
            f'data-tag="{" ".join(theme.tags)}" data-colour="{" ".join(theme.colours)}" data-words="{text(theme.copy("catalogue_description", self.locale))}">'),
            f'<div class="card-shot">{picture}</div>',
            f'<h{level}><a class="card-link" href="{self.page(theme)}">{name}</a></h{level}>',
            f'<div class="card-use">{text(theme.copy("use_case", self.locale))}</div>',
            f'<div class="card-foot"><span class="card-category">{text(self.label("categories", theme.category))}</span>',
            (f'<a class="card-demo" href="{self.demo(theme)}" aria-label="{text(self.say["demo"] + self.say["colon"])} {name}">'
            f'{text(self.say["demo"])}</a></div>'),
            "</article>"))

    # --- the list ------------------------------------------------------------

    def chips(self) -> str:
        def chip(key: str, name: str, count: int) -> str:
            pressed = "false" if key else "true"
            return (f'<button type="button" class="sc-filter-chip" data-value="{key}" aria-pressed="{pressed}">'
                    f'{text(name)} <span class="chip-count">{count}</span></button>')
        rows = [chip("", self.say["all"], len(self.themes))]
        for key in self.used("categories"):
            rows.append(chip(key, self.label("categories", key), sum(t.category == key for t in self.themes)))
        return "\n".join(rows)

    def select(self, field: str, kind: str) -> str:
        options = [f'<option value="">{text(self.say[f"any_{field}"])}</option>']
        for key in self.used(kind):
            name = self.say["families"][key] if kind == "colours" else self.label(kind, key)
            options.append(f'<option value="{key}">{text(name)}</option>')
        return (f'<div class="finder-field"><label for="find-{field}">{text(self.say[field])}</label>'
                f'<select id="find-{field}" name="{field}">{"".join(options)}</select></div>')

    def finder(self) -> str:
        say = self.say
        return "\n".join((
            f'<form class="finder" id="finder" role="search" aria-label="{text(say["finder"])}" action="{self.home}" method="get">',
            '<div class="finder-row">',
            (f'<div class="finder-field finder-search"><label for="find-q">{text(say["search"])}</label><div class="finder-box">'
            f'<input id="find-q" name="q" type="search" autocomplete="off" placeholder="{text(say["search_hint"])}" />'
            f'<button type="submit" class="finder-go" aria-label="{text(say["search"])}">{MAGNIFIER}</button></div></div>'),
            self.select("tag", "tags"), self.select("colour", "colours"), "</div>",
            f'<div class="finder-chips" role="group" aria-label="{text(say["category"])}">', self.chips(), "</div>",
            '<div class="finder-status">',
            (f'<p id="finder-count" role="status" data-found="{text(say["found"])}" data-none="{text(say["none"])}">'
            f'{text(say["found"].format(n=len(self.themes), total=len(self.themes)))}</p>'),
            f'<button type="reset" class="button button-secondary" id="finder-reset" hidden>{text(say["reset"])}</button>',
            "</div>", "</form>"))

    def listing(self) -> str:
        cards = "\n".join(self.card(theme) for theme in self.themes)
        return f'{self.finder()}\n<div class="cards" id="cards">\n{cards}\n</div>'

    # --- a theme's page ------------------------------------------------------

    def hero(self, theme: gallery_data.Theme) -> str:
        say, name = self.say, text(theme.name)
        category = self.label("categories", theme.category)
        downloads = "".join(
            f'<a class="button button-elevated button-secondary" href="/downloads/{theme.slug}.{ext}" '
            f'aria-label="{text(say["download"].format("." + ext) + say["colon"])} {name}" download>.{ext}</a>'
            for ext in ("zip", "tar.gz"))
        return "\n".join((
            '<header class="tp-hero">',
            (f'<nav class="tp-crumbs" aria-label="{text(say["category"])}"><ol>'
            f'<li><a href="{self.home}#themes-heading">{text(say["themes"])}</a></li>'
            f'<li><a href="{self.filtered("category", theme.category)}">{text(category)}</a></li></ol></nav>'),
            f"<h1>{say['heading'].format(name)}</h1>",
            f'<p class="tp-use">{text(theme.copy("use_case", self.locale))}</p>',
            f'<div class="tile-ctas"><a class="button button-elevated" href="{self.demo(theme)}">{text(say["open_demo"])}</a>{downloads}</div>',
            "</header>",
            f'<div class="tp-screen">{self.image(theme, "screen", say["preview"].format(theme.name), "(max-width: 90rem) 94vw, 85rem", eager=True)}</div>',
            f'<h2 class="tp-statement">{text(theme.say(self.locale)["headline"])}</h2>',
            f'<p class="tp-intro">{text(theme.copy("catalogue_description", self.locale))}</p>'))

    def points(self, theme: gallery_data.Theme) -> str:
        tiles = "".join(f"<li><h3>{text(title)}</h3><p>{text(line)}</p></li>" for title, line in theme.say(self.locale)["points"])
        return (f'<section class="tp-section tp-points" aria-labelledby="points">\n<div class="tp-head">'
                f'<h2 id="points">{text(self.say["points"].format(theme.name))}</h2></div>\n<ul>{tiles}</ul>\n</section>')

    def start(self, theme: gallery_data.Theme) -> str:
        """How to use it: the three commands, and what to change first."""
        code = escape(f"curl -LO {ORIGIN}/downloads/{theme.slug}.zip\nunzip {theme.slug}.zip -d themes\nssg build -f themes/{theme.slug}/ssg.toml")
        steps = "".join(f"<li>{text(step)}</li>" for step in self.say["start_steps"])
        block = f'<pre tabindex="0" role="region" aria-label="{text(self.say["start_code"])}"><code>{code}</code></pre>'
        return self.section("start", f'<div class="tp-steps"><ol>{steps}</ol>{block}</div>', self.say["start_lead"].format(theme.name))

    def section(self, key: str, body: str, lead: str = "") -> str:
        intro = f'<p class="tp-lead">{text(lead)}</p>' if lead else ""
        return (f'<section class="tp-section tp-{key}" aria-labelledby="{key}">\n<div class="tp-head">'
                f'<h2 id="{key}">{text(self.say[key])}</h2>{intro}</div>\n{body}\n</section>')

    def elements(self, theme: gallery_data.Theme) -> str:
        tiles = []
        for number, (element, line) in enumerate(zip(theme.data["elements"], theme.say(self.locale)["elements"], strict=False), 1):
            title = element["title_fr" if self.locale == "fr" else "title"]
            alt = self.say["element_alt"].format(element=title, theme=theme.name)
            picture = self.image(theme, f"element-{number}", alt, "(max-width: 40rem) 92vw, (max-width: 64rem) 46vw, 28rem")
            tiles.append(f'<li><figure><div class="card-shot">{picture}</div><figcaption>'
                         f'<a class="card-link" href="{theme.element_url(element, self.locale)}">{text(title)}</a>'
                         f'<p class="tp-caption">{text(line)}</p>'
                         "</figcaption></figure></li>")
        return self.section("elements", '<ul class="tp-shots">\n' + "\n".join(tiles) + "\n</ul>", self.say["elements_lead"])

    def modes(self, theme: gallery_data.Theme) -> str:
        say, name = self.say, theme.name
        desk = self.image(theme, "screen-dark", say["dark_preview"].format(name), "(max-width: 64rem) 92vw, 54rem")
        phones = "".join(f'<div class="tp-phone">{self.image(theme, shot, say[alt].format(name), "(max-width: 64rem) 44vw, 14rem")}</div>'
                         for shot, alt in (("phone", "phone_preview"), ("phone-dark", "phone_dark_preview")))
        return self.section("modes", f'<div class="tp-stage"><div class="card-shot">{desk}</div>{phones}</div>', say["modes_lead"])

    def colours(self, theme: gallery_data.Theme) -> str:
        swatches = "".join(
            f'<li><svg viewBox="0 0 10 6" preserveAspectRatio="none" aria-hidden="true" focusable="false"><rect width="10" height="6" fill="{c}"/></svg>'
            f"<span>{text(self.colour_name(c))}</span> <code>{c}</code></li>" for c in theme.shots["colours"])
        return self.section("colours", f'<ul class="tp-swatches">{swatches}</ul>', self.say["colours_lead"])

    def tags(self, theme: gallery_data.Theme) -> str:
        names = sorted(theme.tags, key=lambda tag: fold(self.label("tags", tag)))
        pills = "".join(f'<li><a href="{self.filtered("tag", tag)}">{text(self.label("tags", tag))}</a></li>' for tag in names)
        return self.section("tags", f'<ul class="tp-pills">{pills}</ul>', self.say["tags_lead"])

    def details(self, theme: gallery_data.Theme) -> str:
        say = self.say
        rows = (
            (say["best_for"], text(self.words["categories"][theme.category][f"for_{self.locale}"])),
            (say["layouts"], theme.layouts), (say["pages"], theme.pages), (say["version"], text(theme.data["version"])),
            (say["licence"], text(theme.data["license"])), (say["requires"], f'SSG {text(theme.data["min_ssg_version"])}'))
        facts = "".join(f"<div><dt>{text(term)}</dt><dd>{value}</dd></div>" for term, value in rows)
        shared = "".join(f"<li>{text(item)}</li>" for item in say["every_list"])
        source = f'<p><a class="button button-secondary" href="{REPOSITORY}/tree/main/themes/{theme.slug}" rel="noopener noreferrer">{text(say["source"])}</a></p>'
        return self.section("details", f'<div class="tp-facts"><div><dl>{facts}</dl>{source}</div>'
                                       f'<div><h3>{text(say["every"])}</h3><ul class="tp-every">{shared}</ul></div></div>')

    def pager(self, theme: gallery_data.Theme) -> str:
        place, links = self.themes.index(theme), []
        for step, key in ((-1, "previous"), (1, "next")):
            other = self.themes[(place + step) % len(self.themes)]
            links.append(f'<a class="tp-{key}" rel="{"prev" if step < 0 else "next"}" href="{self.page(other)}">'
                         f'<span>{text(self.say[key])}</span> <b class="tp-name">{text(other.name)}</b></a>')
        return f'<nav class="tp-pager" aria-label="{text(self.say["themes"])}">{"".join(links)}</nav>'

    def graph(self, theme: gallery_data.Theme, title: str, description: str) -> str:
        """schema.org: what the theme is, and where its page sits."""
        page, home = ORIGIN + self.page(theme), ORIGIN + self.home
        crumbs = [(self.say["themes"], home), (theme.name, page)]
        data = {"@context": "https://schema.org", "@graph": [
            {"@type": "SoftwareApplication", "@id": f"{page}#theme", "name": f"{theme.name} ({title.split(' | ')[0]})", "description": description,
             "url": page, "image": theme.picture("screen")[1].split(", ")[-1].split(" ")[0], "inLanguage": self.say["language"],
             "applicationCategory": "DesignApplication", "operatingSystem": "Any", "softwareVersion": theme.data["version"],
             "license": f"{REPOSITORY}/blob/main/LICENSE-MIT", "downloadUrl": f"{ORIGIN}/downloads/{theme.slug}.zip",
             "keywords": ", ".join([self.label("categories", theme.category), *(self.label("tags", t) for t in theme.tags)]),
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": n, "name": name, "item": url} for n, (name, url) in enumerate(crumbs, 1)]}]}
        return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>'

    def theme_page(self, theme: gallery_data.Theme) -> tuple[dict, str]:
        title, description = theme.say(self.locale)["title"], theme.say(self.locale)["description"]
        related = "\n".join(self.card(other) for other in gallery_data.similar(theme, self.themes))
        body = "\n".join((
            f'<article class="tp" data-theme-page="{theme.slug}">', self.hero(theme), self.points(theme), self.elements(theme), self.modes(theme),
            f'<div class="tp-pair">{self.colours(theme)}\n{self.tags(theme)}</div>', self.start(theme), self.details(theme),
            self.section("related", f'<div class="cards">\n{related}\n</div>'), self.pager(theme), "</article>",
            self.graph(theme, title, description)))
        meta = {"title": title, "description": description, "layout": "theme", "page_path": f"themes/{theme.slug}/",
                "og_path": f"{theme.slug}/images/screenshot.png", "translation_key": f"theme-{theme.slug}",
                "keywords": ", ".join(["ssg theme", theme.name, *(self.label("tags", t) for t in theme.tags)])}
        return meta, body

    # --- the footer ----------------------------------------------------------

    def footer(self) -> dict:
        def links(rows: list[tuple[str, str]]) -> str:
            return "".join(f'<li><a href="{href}">{text(name)}</a></li>' for name, href in rows)
        return {"footer_theme_links": links([(t.name, self.page(t)) for t in self.themes]),
                "footer_category_links": links([(self.label("categories", c), self.filtered("category", c)) for c in self.used("categories")]),
                **{key: self.say[key] for key in ("footer_themes", "footer_categories", "footer_built", "footer_source", "footer_sitemap", "footer_legal")}}


def fold(value: str) -> str:
    """Sort key: accents and case do not move a French word."""
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFKD", value) if not unicodedata.combining(c)).casefold()


def front_matter(values: dict) -> str:
    return "".join(f"{key}: {json.dumps(value, ensure_ascii=False)}\n" for key, value in values.items())


def split(page: str) -> tuple[str, str]:
    _, head, body = page.split("---\n", 2)
    return head, body


def stage(gallery: Gallery, folder: Path) -> None:
    """Fill one language's pages in the staging folder."""
    home = folder / "index.md"
    head, body = split(home.read_text(encoding="utf-8"))
    if body.count(MARKER) != 1:
        raise ValueError(f"{home}: needs exactly one {MARKER}")
    shared = {"page_path": "", "og_path": "images/screenshot.png", **gallery.footer()}
    for page in folder.glob("*.md"):
        own_head, own_body = split(page.read_text(encoding="utf-8"))
        page.write_text(f"---\n{own_head}{front_matter(shared)}---\n{own_body.replace(MARKER, gallery.listing())}", encoding="utf-8")
    (folder / "themes").mkdir()
    for theme in gallery.themes:
        meta, markup = gallery.theme_page(theme)
        own = {**shared, **meta}
        kept = "".join(line for line in head.splitlines(keepends=True) if line.split(":", 1)[0] not in own)
        (folder / "themes" / f"{theme.slug}.md").write_text(f"---\n{kept}{front_matter(own)}---\n\n{markup}\n", encoding="utf-8")


def main(argv: list[str]) -> int:
    global ORIGIN
    staging, ORIGIN = Path(argv[1]), argv[2].rstrip("/")
    public = Path(argv[3]) if len(argv) > 3 else REPO / "public"
    shutil.copytree(REPO / "showcase" / "content", staging)
    themes, words = gallery_data.load(REPO, public), taxonomy.load(REPO)
    for locale in gallery_data.LOCALES:
        stage(Gallery(themes, words, gallery_data.strings(REPO), locale), staging if locale == "en" else staging / "fr")
    print(f"gallery: {len(themes)} themes A to Z, {2 * len(themes)} theme pages")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
