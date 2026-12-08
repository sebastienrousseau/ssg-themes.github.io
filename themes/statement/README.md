# camt053.com

The production theme of <https://camt053.com>: the product site of camt053, an open-source Python library, CLI and REST API that read ISO 20022 camt.053, camt.052 and camt.054 bank statements and generate validated reversing entries. It is derived from the pain001.com theme (`themes/pain001`), on the PRISM design, with a mega-menu top bar, a product home page, long-form content pages and a 404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/statement/>
- **Licence:** MIT
- **Requires:** ssg 0.0.50+ (the site builds with the latest release)
- **Tier:** site theme. This is the theme of one live site, carrying its chrome, origins and page budget.

## Where it comes from

`_layouts/` is the site's own layout set, kept identical to `camt053.github.io`:

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the Developers panel; footer with the mode and motion controls and the author credit |
| `_layouts/index.html`, `page.html`, `404.html` | The home page, the content page and the not-found page |
| `_layouts/styles.css`, `main.js`, `theme-init.js` | PRISM's stylesheet and scripts, as the pain001.com theme carries them; the `@font-face` URLs are relative to the stylesheet |
| `_layouts/camt053-prism.css`, `camt053-prism.js` | The pain001.com theme's additions on top of PRISM, unchanged but for the bookmark storage key |

Compared with `themes/pain001`, it drops the browser demo, comparison, bank-evidence and contact layouts (camt053.com has none of those pages), the analytics and event scripts, and the reCAPTCHA and Formspree origins from the CSP. Every image (logo, favicon, social card) loads from cloudcdn.pro, which the CSP allows for `img-src`.

`content/` holds the site's English pages, copied from its `_posts/`. `assets/_root/` holds the files the layouts load from the site root: the Inter and JetBrains Mono subsets (SIL Open Font License 1.1) and `security.txt`.

## Fidelity gate

The site's CI checks out this repository at a pinned commit and fails when its `_layouts/` differ from `themes/statement/_layouts/`. A layout change is made here first, then the site bumps its pin in the same pull request that copies the change.

## Known limits

- **Root-only.** Links and assets are root-absolute, as on the live site. The gallery build re-bases them onto `/camt053/` (`scripts/rebase_links.py`).
- **English only.**
- **Links to docs.camt053.com.** The Documentation page links the library's Sphinx manual, which the theme does not carry.
