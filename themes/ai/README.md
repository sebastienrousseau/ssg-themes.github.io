# AI

A Versatile Environment for Learning and Answers.

Documentation for an AI assistant product in many locales. One shell with header and footer partials gives every page:

- a top bar with search, version and language menus and the System / Light / Dark mode control
- a collapsible section sidebar
- docs pages with breadcrumbs, a table of contents, and previous and next links
- a landing page with an interactive terminal demo
- a documentation search and ask dialog over same-origin JSON indexes, with an optional assistant endpoint

The tokens are flat light and dark colours gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/ai/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.50+ (built and gated with 0.0.77)
- **Category:** Documentation

The layouts are anonymous: they print no site, product or person. The brand, icons, links, sidebar and every interface label come from front matter. A site keeps its own words per locale, and its `_layouts/` stay byte-identical to this theme's.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, Open Graph, icons, JSON-LD (`WebSite`, `TechArticle`), `{{> header}}`, the `main` block, `{{> footer}}`, the search dialog, scripts |
| `_layouts/header.html` | Top bar: menu toggle, brand, the generator's search slot, up to three links, version menu, language menu, mode control |
| `_layouts/footer.html` | Up to four links, copyright, an optional note, the SSG credit |
| `_layouts/partials/sidebar.html`, `partials/search.html` | The section sidebar and the search and ask dialog |
| `_layouts/index.html` | Landing page: eyebrow, title, lead, up to six badges, two calls to action, then the page body |
| `_layouts/page.html` | Docs page: breadcrumbs, eyebrow, title, description, body, previous and next links, table of contents |
| `_layouts/404.html` | Not-found page without a table of contents |
| `_layouts/styles.css` | Gallery tokens (`--bg`, `--surface`, `--ink`, `--accent`, `--line`, ...) in light, dark and a Display P3 block, then components |
| `_layouts/theme-init.js`, `main.js` | Mode restore before first paint; mode control, drawer, menus, current page, pagination, table of contents, breadcrumbs, copy buttons, tabs, the dialog, the terminal demo, the service worker |

## Front matter

ssg 0.0.77 gives layouts no site-wide variables and no nested front matter, so every page carries flat keys. Leave a key empty and its element is left out.

| Keys | Used for |
| --- | --- |
| `brand_logo` (an image shown instead of the theme mark), `brand_strong`, `brand_rest`, `home_url`, `name`, `title_suffix` | Brand in the top bar, `og:site_name`, the title suffix |
| `favicon_ico`, `favicon_svg`, `apple_touch_icon`, `og_image`, `theme_color`, `fonts_css` | Icons, card image, theme colour, an optional font stylesheet |
| `img_origin`, `media_origin` | Extra origins the CSP allows for images and media |
| `top_1_label` ... `top_3_url` | Top bar links |
| `ver_current`, `ver_links` | Version menu: the current label and raw `<li>` links |
| `lang_code`, `lang_change`, `label_langs`, `en_current`, `fr_current` | Language selector (`_layouts/partials/lang-switch.html`): the current code, the toggle's action and group labels, and `' aria-current="true"'` on the current language |
| `sidebar` | The sidebar: raw `<details>` groups of links; main.js marks the current page and opens its group |
| `foot_1_label` ... `foot_4_url`, `copyright`, `footer_note` | Footer |
| `org_name`, `org_url` | JSON-LD publisher |
| `search_index`, `qa_index`, `assistant_endpoint`, `sw_url` | Search index (`{docs:[{u,t,d}], postings}`), optional question-and-answer pairs (`{pairs:[{q,a,src}]}`), optional assistant endpoint, service worker |
| `hero_eyebrow`, `hero_title`, `hero_lead`, `badge_1` ... `badge_6`, `cta_1_label` ... `cta_2_url` | Landing page |
| `jsonld_kind` | `howto` or `faq` adds that structured data from the page body |
| `t_*` | Every interface label (skip link, menus, search, ask, copy, pagination, mode names) |
| `title`, `description`, `category`, `language`, `locale`, `translation_key` | Per-page head and heading |

### Ask the documentation

With `search_index` set, visitors can ask a question without an AI service.
The dialog first matches optional `qa_index` pairs, then shows ranked pages and
their indexed descriptions. Rebuild the example indexes whenever content changes:

```sh
python3 themes/ai/scripts/build-search.py
```

The script reads the theme content, titles, descriptions and FAQ disclosure rows.
For a separate site, adapt its content path, public URLs and output path to match
your site before using it.

To use a language model, set `assistant_endpoint` in the front matter of each
page (or in `chrome/chrome.toml` and sync the pages). It must be a same-origin
URL controlled by the site owner. The browser sends a JSON POST with
`{"question":"..."}` and expects a JSON response containing a non-empty
`answer` string. The endpoint is responsible for retrieving documentation,
calling the chosen model, protecting credentials, and applying its own access
controls and rate limits. Do not put model API keys in the site or endpoint URL.
Questions are sent to that endpoint when configured; tell visitors about any
further processing in your privacy notice. If the endpoint fails, times out, or
returns an invalid response, the dialog identifies the fallback and searches
the local indexes. Without an endpoint, questions stay in the browser.

### Keeping the keys in one place

`scripts/sync-chrome.py` writes these keys into each page from one `chrome/chrome.toml` (with the sidebar in `chrome/sidebar.html`). It merges `[all]`, `[locale.<code>]`, `[layout.<layout>.<code>]` and `[[paths]]` globs, later wins. A page's locale is its first content directory when that names a configured locale.

```sh
python3 scripts/sync-chrome.py --config chrome/chrome.toml --content content
python3 scripts/sync-chrome.py --check --config chrome/chrome.toml --content content  # in CI
```

## Content markup

- Tabs: `<div class="tabs"><div class="tab-list" data-label="…"><button type="button">…</button>…</div><div class="tab-panel">…</div>…</div>`. Without script every panel shows.
- Admonitions: `<div class="admonition" data-type="note|tip|warning|caution|info">`.
- Terminal demo: a `form[data-thinking]` with a `.tui-replies` list of `[data-reply]` elements; `data-match` is a regular expression, `data-tool` holds `|`-separated tool lines, and the one without `data-match` is the fallback.

## Sample

The included pages document AI in English and French and are MIT-licensed like the layouts.
