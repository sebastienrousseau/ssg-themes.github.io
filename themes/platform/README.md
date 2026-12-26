# Platform

A theme for a company with a family of products: a company home page, a long page for each product and documentation pages, on one strict Content-Security-Policy and light and dark tokens gated at WCAG AAA. Platform is anonymous. Every name, logo, card image and link comes from `ssg.toml` and front matter, so a site can adopt the layouts unchanged and keep them identical to this theme.

- **Demo:** <https://themes.static-site-generator.com/platform/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+ (built and tested with 0.0.77)
- **Tier:** site theme, the production layouts of a live site, with its page budget.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The one shell: head, CSP, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Brand, menu toggle, primary navigation and mode control; footer with the brand, two link lists, copyright and the "Made with Static Site Generator" link |
| `_layouts/company.html` | Company home: hero with the company mark, product cards, the family table, principles and trust |
| `_layouts/index.html` | Product page: hero, scored readout, comparison, scoring ledger, evidence, method, integrations, graph, trust, dates, FAQ, install |
| `_layouts/page.html`, `404.html` | Documentation pages and the not-found page |
| `_layouts/partials/csp.html` | The page's Content-Security-Policy, own origin only |
| `_layouts/partials/family.html` | The product family table; a site can generate it from a list of its products |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components; Skeletonic CSS core |
| `_layouts/main.js`, `theme-init.js` | Menu, mode control and copy buttons |

## Front matter

Every page carries the same chrome keys, so the header and footer are identical across a section:

- **Head:** `title`, `description`, `og_locale`, `og_image`, `og_image_width`, `og_image_height`, `favicon_ico`, `favicon_svg`, `apple_touch_icon`, `theme-color`, and `go_import` when a page answers `go get`.
- **Style:** `theme_style` is `style-company` (deep blue) or `style-product` (amber on graphite).
- **Header:** `brand_href`, `brand_label`, `brand_text`, `brand_logo`, `brand_logo_dark`, `brand_logo_width`, `brand_logo_height` (empty `brand_logo` shows the theme mark from `assets/marks/`; so do empty `footer_logo` and `hero_mark`, and empty `favicon_svg` makes it the favicon), and `nav_links` (raw HTML anchors).
- **Footer:** `footer_brand`, `footer_logo`, `footer_logo_dark`, `footer_logo_class`, `footer_logo_width`, `footer_logo_height`, `footer_note`, `footer_links_title`, `footer_links`, `footer_project_title`, `footer_project_links` (raw HTML list items), `copyright_year`, `copyright_holder`, `copyright_url`, `footer_license`, and `footer_after_license` (raw HTML). `slug_made_with` and `label_made_with` set the path and text of the credit link, defaulting to `made-with-static-site-generator/` and "Made with Static Site Generator".
- **Language:** `language` (`en-GB` or `fr-FR`), `translation_key` (the same on a page and its translation, for hreflang), and the selector keys `lang_code`, `lang_change`, `label_langs`, `en_current`, `fr_current`.
- **Interface text:** `label_skip`, `label_menu`, `label_nav`, `label_theme`, `label_theme_light`, `label_theme_dark`, `label_theme_system`, `label_home_page` (404), and `label_search*` for the generator's search widget, which `main.js` relabels from them. The family table takes `family_*` keys and `family_rows` (raw HTML rows); the product layout takes `label_score_aria`, `label_grade`, `label_ledger_*` and the `label_*_region` names of its scrolling tables.
- **Product page:** `software_*` keys add a `SoftwareSourceCode` node to the JSON-LD; `faq_*_q` and `faq_*_a` add a FAQPage. `compare_table` and `context_table` are raw HTML tables.

The sample pages under `content/` show every key in use.

## Fidelity gate

A site that adopts Platform checks out this repository at a pinned commit and fails its CI when its `_layouts/` differ from `themes/platform/_layouts/`, apart from the two partials it keeps as its own (its Content-Security-Policy and its family table). A layout change is made here first, then the site bumps its pin.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/platform/` (`scripts/rebase_links.py`).
- **Two languages.** English at `/` and French at `/fr/` (`content/fr/`, translated slugs). The generator's search index is English only, so search on a French page returns English pages.
- **Own origin only.** The CSP allows images from the site's own origin. A site that serves images from an image host adds that origin to `img-src` in its copy of `partials/csp.html`.
