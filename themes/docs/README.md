# Docs

One documentation theme for [Static Site Generator](https://github.com/sebastienrousseau/static-site-generator) that covers an API reference, SDK and library guides and app manuals, with semantic search and cited answers built in. Nothing runs on a server and nothing leaves the reader's browser.

Live demo: <https://themes.static-site-generator.com/docs/>. The API, libraries and apps in the demo belong to the fictional sample brand **Docs** and are labelled as such; the guide and concept pages document the theme itself.

![Docs screenshot](images/screenshot.png)

## What it is for

Developer documentation organised the Diataxis way, in four navigator groups (Get started, Guides, Concepts and Reference), in more than one language. The look is a calm documentation browser: neutral greys and one violet accent, the platform's own interface face (SF Pro on Apple devices, Segoe UI, Roboto or the system face elsewhere, nothing downloaded), a topic navigator beside one reading column, and code listings that follow the light or dark scheme.

## Search and answers

| Part | What it does |
| --- | --- |
| Index | `tools/build_search.py` splits every page at its `##` and `###` headings and writes `assets/search-<locale>.json`. It loads only when the search field is first used. |
| Ranking | BM25 over sections, with heading and title words weighted up, a stemmer, stop words, a developer synonym list, prefix matching as you type and typo repair by letter trigrams |
| Word vectors | Related words learned from your own pages at build time (PPMI co-occurrence), added to the query at a low weight |
| Ask the docs | Picks the sentences from the top sections that best match the question and shows them with numbered links to each source. Extractive only: no language model, no network. When the docs do not answer, it says so. |
| Keyboard | `/` or `Ctrl K` (`⌘ K`) focuses search; arrow keys move through results; `Enter` opens; `Esc` closes |

There is exactly one search field, in the masthead. The theme marks it with `data-replaces="ssg-search-widget"`, so SSG does not inject its own search button and dialog as well.

Run `python3 tools/build_search.py` after changing content, and `--check` in CI to fail a build whose index is stale.

## For assistants and agents

- **Copy page** and **View as Markdown** on every documentation page; each page has a `.md` copy beside it and a `rel="alternate" type="text/markdown"` link.
- `llms.txt` lists every page with a one-line summary; `llms-full.txt` holds every page in reading order.
- JSON-LD: `TechArticle` and `BreadcrumbList` on every documentation page, `FAQPage` where a page has a Questions section, `SoftwareApplication` on the home page.
- Related pages, computed from the text at build time.

## Home page

| Section | Purpose |
| --- | --- |
| Hero | Headline, one sentence, one button and one text link, and the real three-line install command |
| Start where your question is | Six quiet tiles, one per kind of page, each a title and one line |
| Ask the docs | What search does, with a worked answer quoted from the pages |
| Popular tasks | Four links straight to the sections most readers want |

## Documentation pages

| Region | Purpose |
| --- | --- |
| Topic navigator | Four Diataxis groups in a column with a hairline edge; the current page carries `aria-current` |
| Title block | The page's group as an eyebrow, heading, one-sentence abstract, then Copy page, View as Markdown and Ask the docs as quiet text actions. Sample pages say so in a callout. |
| On this page | The page's sections with scrollspy, in a right-hand column on wide screens and a fold on narrow ones |
| API reference | Each endpoint's description and parameters beside its request and response, split 38.2 / 61.8, with copy on every block |
| Page foot | Related pages, Edit this page, Report a problem, the Updated date, and named previous and next links |

## Proportion

Every length comes from phi = 1.618: spacing is 1rem times a power of phi (`--space-3xs` 0.382rem to `--space-2xl` 6.854rem), type steps are powers of its square root (0.786rem to 3.33rem), line height is 1.618, the page width is the 41.5rem reading measure times phi, and two-column splits are 61.8 / 38.2.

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

No client-side framework, no web fonts and no third-party requests. Every page stays inside the repository's 30 KB gzipped budget, which `make check-weight` enforces.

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
