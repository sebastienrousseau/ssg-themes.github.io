# pain001.com

The production theme of <https://pain001.com>: the website of Pain001, an open-source ISO 20022 payment initiation suite (a Python library and CLI, a REST API, an MCP server for AI agents, an LSP server, and SWIFT MT101 and Excel loaders). It is built on the PRISM design, as crypto-service.co is, with a mega-menu top bar, a product home page, an in-browser demo layout, a comparison layout, a bank-evidence layout, a contact form, long-form content pages and a 404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/pain001/>
- **Licence:** MIT
- **Requires:** ssg 0.0.50+ (the site builds with the latest release)
- **Tier:** site theme. This is the theme of one live site, carrying its chrome, origins and page budget.

## Where it comes from

`_layouts/` is the site's own layout set, copied from `pain001.github.io` and kept identical to it:

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the Developers and For banks panels; footer with the mode control and the author credit |
| `_layouts/index.html`, `page.html`, `404.html` | The home page, the content page and the not-found page |
| `_layouts/try.html`, `comparison.html`, `for-banks.html`, `contact.html` | The browser demo, the competitor comparison, the bank-evidence page and the contact form |
| `_layouts/styles.css`, `main.js`, `theme-init.js` | PRISM's stylesheet and scripts; the `@font-face` URLs are relative to the stylesheet, so the fonts load under `/pain001/` |
| `_layouts/pain001-prism.css`, `pain001-prism.js` | The site's additions on top of PRISM |

The theme has no `skeletonic.min.css`: PRISM is its own design system, and a site theme is not required to carry the gallery archetypes' core.

`content/` holds the English pages the site's header and footer link to, copied from its `_posts/`. Links to pages the demo does not carry point at pain001.com. The site generates some pages at build time, from the pain001 library (message specifications, the example corpus) or from translation tables (its other languages); the theme has a short page in their place that links to the live one.

`assets/_root/` holds the files the layouts and pages load from the site root: the Inter and JetBrains Mono subsets (SIL Open Font License 1.1), the logo, the photographs the home page uses, the social card, the page scripts and `security.txt`.

## Fidelity gate

The site's CI checks out this repository at a pinned commit and fails when its `_layouts/` differ from `themes/pain001/_layouts/`. A layout change is made here first, then the site bumps its pin in the same pull request that copies the change.

## Known limits

- **Root-only.** Links and assets are root-absolute, as on the live site. The gallery build re-bases them onto `/pain001/` (`scripts/rebase_links.py`).
- **English only.** The site's other languages are generated at build time and are not carried here.
- **The demo does not run here.** `/try/` loads the Python runtime and the example corpus from the site root, which the theme does not ship (tens of megabytes); its page and layout render, and the validator itself runs on pain001.com.
- **Mode control.** The footer's three-state control draws SVG glyphs in the theme's colours. The site's own gate rejects emoji in a stylesheet's `content`, which is how the gallery's control draws its glyphs, so the theme keeps the site's control and the gallery's modes suite reports it.
- **pa11y needs-review items.** axe cannot measure the contrast of the check and tick glyphs (characters outside the Basic Multilingual Plane), text beside the home page's overlapping hero elements, or a select drawn with a gradient chevron, and the gallery's pa11y config counts each as an error. The live site has the same items; measured by hand they are 7.7:1 or more in both schemes. On pages without the table of contents the site's post-build adds, a table widens past the reading measure and axe reports its cells as partially obscured.
- **Return pill.** At 1024x768 the comparison page's sticky section menu sits under the gallery's fixed return pill until the page scrolls, which the responsive audit reports as an overlap.
- **No analytics.** The site's beacon and event scripts send nothing from any host but pain001.com.
