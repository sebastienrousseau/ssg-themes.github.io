# Payments

A site-tier theme for a payments and finance product, built on the Fintech theme's design: a mega-menu top bar, a product home page, an in-browser demo layout, a comparison layout, a bank-evidence layout, a contact form, long-form content pages and a 404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/payments/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site builds from these layouts and keeps its `_layouts/` byte-identical to `themes/payments/_layouts/`; everything that names the site lives in the site's own front matter.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the Developers and For banks panels; footer with the "Made with Static Site Generator" link, the language menu and the mode control |
| `_layouts/index.html`, `page.html`, `404.html` | The home page, the content page and the not-found page |
| `_layouts/try.html` | The browser demo: guidance rail, file input, findings table and XML output |
| `_layouts/comparison.html` | A comparison hero with a summary card; the comparison sections are the page body |
| `_layouts/for-banks.html` | The evidence page: verification steps, evidence grid and review table |
| `_layouts/contact.html` | The contact form |
| `_layouts/styles.css`, `main.js`, `theme-init.js` | The Fintech theme's stylesheet and scripts; the `@font-face` URLs are relative to the stylesheet |
| `_layouts/payments-prism.css`, `payments-prism.js` | Additions on top of the Fintech design: the Contents rail, the matrix, the demo and the form |

`content/` holds neutral sample pages for every link the header and footer carry, including short sample pages for the French, German, Dutch, Spanish and Italian editions the language menu links to. `assets/_root/` holds the Inter and JetBrains Mono subsets (SIL Open Font License 1.1), the demo scripts, three sample CSV files and a sample `security.txt`. Photographs are served from cloudcdn.pro.

## Front matter a site sets to brand it

The layouts read only the page's own front matter, so the site-wide keys go on every page.

Every page:

| Key | Used for |
| --- | --- |
| `brand_name` | Logo text, nav labels, feed titles, JSON-LD `WebSite` name |
| `brand_url` | JSON-LD `WebSite` `@id` and `url` (with a trailing slash) |
| `og_image`, `og_image_width`, `og_image_height` | Social card; the meta tags are omitted when `og_image` is unset |
| `brand_icon` | Favicon and touch icon; omitted when unset |
| `form_origin` | Added to the CSP `form-action` |
| `csp_script_origins`, `csp_frame_origins`, `csp_connect_origins` | Optional extra CSP origins for `script-src`, `frame-src` and `connect-src` |
| `storage_prefix` | Prefix of the saved-pages key in local storage (`<prefix>:bookmarks`) |
| `analytics_script`, `analytics_token`, `events_script` | Optional analytics scripts; nothing loads when unset |
| `mcp_name`, `mcp_url`, `lsp_name`, `lsp_url`, `mt101_url`, `xlsx_url` | Product names and links in the Developers panel and the footer |
| `repo_url`, `repo_label` | Optional source-code link in the footer |
| `footer_note` (HTML), `footer_independence`, `footer_origin` | Optional footer lines |
| `slug_made_with`, `label_made_with` | Path (after the site root) and text of the footer credit link; they default to `made-with-static-site-generator/` and "Made with Static Site Generator" |

Home page (`layout: index`): `ribbon_html`, `ribbon_expires`, `hero_picture`, `tile_picture_1` to `tile_picture_3`, `feature_picture`, `briefing_picture` (each a whole `<picture>` element), `install_command`, `cli_name`, `package_name`, `module_name`, `mt101_package`, `xlsx_package`, `specimen_bic`, `proof_strip`, `proof_grid`, `sdk_tile`, `spec_strip` (HTML).

Demo (`layout: try`): `network_note`, `sample_prefix`, `package_name`, and optionally `source_url`.

Comparison (`layout: comparison`): `hero_label`, `hero_heading` (HTML), `hero_lead`, `summary_items` (HTML `<li>` elements), `summary_source` (HTML); the sections go in the page body.

Evidence (`layout: for-banks`): `headline`, `fetch_command`, `provenance_command`, `releases_url`, `attestations_url`, `scorecard_url`, `scorecard_note`.

Contact (`layout: contact`): `form_action`, `form_subject`, `form_note` (HTML), `security_url`, and optionally `recaptcha_sitekey` and `form_script` for a spam check.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/payments/` (`scripts/rebase_links.py`).
- **The demo does not run here.** `/try/` loads a Python runtime and a library bundle that a site ships beside its pages; the theme does not carry them, so the page and its layout render without the validator.
- **Contents rail by script.** `payments-prism.js` builds the heading anchors and the Contents rail when the page loads, because ssg has no table-of-contents step a layout can call.
- **Mode control.** The footer's three-state control draws SVG glyphs in the theme's colours rather than the gallery's emoji.
