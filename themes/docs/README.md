# Docs

A documentation portal theme for [Static Site Generator](https://github.com/sebastienrousseau/static-site-generator): a search-first home page that sends readers to the right topic, and documentation pages built for reading, scanning and copying code.

Live demo: <https://themes.static-site-generator.com/docs/>. The demo carries the fictional sample brand **Tarnel**; its pages document the theme itself.

![Docs screenshot](images/screenshot.png)

## What it is for

Product and project documentation: install guides, configuration guides, reference pages and release notes, in more than one language. Where the [Manual](../manual/) theme is a step-by-step user manual, Docs is the portal a product's documentation lives in.

## Home page

| Section | Purpose |
| --- | --- |
| Hero | One headline, one sentence, a large search field (`Ctrl K` or `⌘ K`), and two calls to action |
| Browse by topic | A bento of five topic cards; Get started takes a double tile with the real install command |
| Popular tasks | Four links straight to the sections most readers want |
| Code demo | Platform tabs with a copy button and a note callout, the components your pages use |
| Closing | Repeats the primary action beside Report a problem |

## Documentation pages

| Region | Purpose |
| --- | --- |
| Side navigation | Grouped into Get started, Guides, Reference and Releases; the current page carries `aria-current` |
| Title block | Breadcrumb, heading, one-sentence abstract, version badge and Updated date |
| On this page | The page's sections, in a right-hand column on wide screens and a fold on narrow ones |
| Body | Code blocks with a language bar and copy button, code tabs, note and caution callouts, tables |
| Page foot | Edit this page, Report a problem, and named previous and next links |

Tabs and callouts are plain HTML inside Markdown:

```html
<div class="tabs" data-tabs>
<div class="tab-panel">
<p class="tab-label">Linux and macOS</p>
...fenced code block...
</div>
</div>

<div class="callout callout-note" role="note">
<p><strong class="callout-h">Note</strong> Text of the note.</p>
</div>
```

Without JavaScript every tab panel shows under its label, the side navigation and contents stay open, and the search field is hidden; nothing needed for reading depends on scripts.

## Accessibility

Colour is declared once as custom properties. Every pair the theme renders is asserted at **WCAG AAA (7:1)** for text in both colour schemes by `scripts/contrast.py`, and borders and focus rings are held to 4.5:1 (`STRICT_NONTEXT`). `make check-aaa` measures what the browser paints: rendered contrast, 44 by 44 pixel targets, heading order, landmarks, reflow across viewports and focus visibility. The theme's [accessibility statement](https://themes.static-site-generator.com/docs/accessibility/) lists what it meets and what it leaves to your content.

The masthead is opaque by default and translucent only inside `@supports (backdrop-filter)`, and opaque again under `prefers-reduced-transparency`. The one motion, topic tiles rising a few pixels as they scroll in, uses transform only and is off under `prefers-reduced-motion`.

## Multilingual

Every visible string is front matter rather than markup, so a new language is a directory and a list entry:

```toml
[i18n]
default_locale = "en"
locales = ["en", "fr"]
url_prefix = "sub_path"
```

`content/content.schema.toml` lists every key; the demo's front-matter reference page explains them. The theme ships English and French.

## Weight

No client-side framework, no web fonts and no third-party requests. Every page stays inside the repository's 20 KB gzipped budget, which `make check-weight` enforces.

## Build

```bash
ssg build -f themes/docs/ssg.toml
```

Or, from this repository:

```bash
make build-docs
make check
```

## Security

Every page carries one Content Security Policy, declared in
`_layouts/base.html` and identical across all themes in this suite:

```
default-src 'self'; base-uri 'none'; object-src 'none';
script-src 'self'; style-src 'self'; img-src 'self' data:;
font-src 'self'; connect-src 'self'; manifest-src 'self';
form-action 'self' {form_origin}
```

No inline script or inline style is permitted, so the generator extracts
both to external files covered by Subresource Integrity. Nothing loads from
a third-party origin.

`form_origin` is the one value you are expected to change. It is set in each
page's front matter and defaults to the placeholder `https://example.com`.
Point it at your own form endpoint before you deploy, or the browser blocks
the POST. If the theme has no form, set it to your own origin and the
directive becomes inert.

## Licence

MIT or Apache-2.0. See [LICENSE-MIT](../../LICENSE-MIT).
