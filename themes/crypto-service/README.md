# crypto-service.co

The production theme of <https://crypto-service.co>: the product site for Crypto Service Suite, an open-source, self-hosted post-quantum cryptography toolkit published as 18 TypeScript npm packages with six thin language SDKs. It is the PRISM design as pain001.com uses it, with a mega-menu top bar, a product home page, long-form content pages for white papers, comparisons and SDK guides, and a 404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/crypto-service/>
- **Licence:** MIT
- **Requires:** ssg 0.0.50+ (the site builds with the latest release)
- **Tier:** site theme. This is the theme of one live site, carrying its chrome, origins and page budget.

## Where it comes from

`_layouts/` is the site's own layout set, copied from `crypto-service.github.io` and kept identical to it:

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the Developers and For banks panels; footer with the mode control and the author credit |
| `_layouts/index.html`, `page.html`, `404.html` | The three page layouts |
| `_layouts/styles.css`, `main.js`, `theme-init.js` | PRISM's stylesheet and scripts; the only change is that the `@font-face` URLs are relative to the stylesheet, so the fonts load under `/crypto-service/` |
| `_layouts/crypto-service.css`, `crypto-service.js` | The site's additions on top of PRISM, including the gallery's three-state mode control |

The theme has no `skeletonic.min.css`: PRISM is its own design system, and a site theme is not required to carry the gallery archetypes' core.

`content/` holds the site's thirty pages in English, with the suite version written in as the site's build writes it. The site is English only, so the theme is too.

`assets/_root/` holds the files the layouts load from the site root: the Inter and JetBrains Mono subsets (SIL Open Font License 1.1), the favicon, the images the sample pages use and `security.txt`.

## Fidelity gate

The site's CI checks out this repository at a pinned commit and fails when its `_layouts/` differ from `themes/crypto-service/_layouts/`. A layout change is made here first, then the site bumps its pin in the same pull request that copies the change.

## Known limits

- **Root-only.** Links and assets are root-absolute, as on the live site. The gallery build re-bases them onto `/crypto-service/` (`scripts/rebase_links.py`).
- **English only.** There is no French locale, because the live site has none.
- **Sample version.** The pages name the suite version they were copied at; the site fills it in from its `VERSION` file at build time.
