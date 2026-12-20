# Banking

Banking is a multilingual product theme for Static Site Generator, made
for payments and finance tools: a product home that leads with what the tool
rejects, long-form reference pages that stay readable at 320 pixels, and an
app layout for a tool that runs in the browser.

![Banking screenshot](images/screenshot.png)

## Build

From the repository root:

```sh
ssg build -f themes/banking/ssg.toml
```

The sample content is in English and French. Pages pair across languages by
`translation_key`, not by path, so slugs can be translated
(`/banking/about/` and `/banking/fr/a-propos/`).

## Layouts

| Layout | Use |
|---|---|
| `index` | Product home: hero, two calls to action, a terminal sample and four linked figures, then the page's Markdown |
| `page` | Long-form page: breadcrumb, eyebrow, the h1 (`heading`), the opening paragraph (`subtitle`), review date and the article; the Markdown starts at `##` |
| `app` | In-browser tool: the page body is the whole tool; `page_scripts` loads its scripts |
| `404` | Not-found page |

`base.html` is the only document shell. `header.html` and `footer.html` are
partials, and every layout extends `base`.

## Your brand lives in front matter

The layouts contain no site name, logo, link or label. Every page sets them
in front matter, which a build script can write for every page from one data
file. The contract is `content/content.schema.toml`; the main keys:

- `site_name`, `home_path`, `logo_url` (the organisation logo in JSON-LD),
  `favicon_url` (an SVG icon; empty uses the theme mark), `og_image`; the
  header draws the theme mark from `assets/marks/`
- `nav_items` (the `<li>` items of the menu)
- the language selector (`_layouts/partials/lang-switch.html`, shared
  by every theme): `lang_code`, `lang_change`, `label_langs`, and
  `en_current`/`fr_current` (`' aria-current="true"'` on the page's own
  language, empty on the other)
- `cta_href`, `cta_label` (the header call to action)
- `footer_tagline`, `footer_columns`, `copyright`, `legal_items`
- every visible control label: `label_nav`, `label_menu`, `label_theme*`,
  `label_skip`, `label_top`, `label_copy*`, `label_toc`...
- for structured data: `founder_name`, `founder_url` and `same_as` (a JSON
  array, `[]` when empty)

Keys rendered raw (`{{!key}}`) are HTML; the rest are escaped text.

## Security

Every page carries one Content Security Policy from `_layouts/base.html`:
same-origin scripts, styles, fonts and images, `base-uri 'self'`,
`object-src 'none'`. Four optional front-matter keys widen it only where a
site declares the need, and all are empty in the sample:

- `image_origin`: one origin that serves your images, such as an image CDN
- `style_src_extra`, `script_src_extra`: extra sources, such as a hash or
  `'wasm-unsafe-eval'` for a WebAssembly tool
- `form_origin`: the origin a form posts to

## Accessibility and resilience

- WCAG 2.2 AAA colour tokens in light and dark schemes, with a Display P3
  accent on wide-gamut screens
- a system, light and dark mode control that remembers the reader's choice
- 44-by-44-pixel targets, visible keyboard focus and a skip link
- a menu disclosure below 1180 pixels, a `<details>` language menu, and both
  usable without JavaScript
- reflow to 320 pixels, reduced-motion and print styles

Automated checks are evidence for the tested pages and environments, not a
permanent certification. Re-run the repository gates after changing content
or colours.

## Fonts

Headings and body text use the Skeletonic system stack (SF Pro on Apple
devices, the platform UI face elsewhere) and code the system monospace. The
theme downloads no font files.

## Licence

MIT.
