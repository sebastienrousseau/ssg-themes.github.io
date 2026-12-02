# Corrallib

The production theme of <https://corrallib.com>: the product site for corralctl, an open-source CLI and MCP server that clones and organises every repository an owner has on six forges. One base layout with a sticky top bar, a hero home page, documentation-style content pages, a contact page and a 404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/corrallib/>
- **Licence:** MIT
- **Requires:** ssg 0.0.50+ (the site builds with the latest release)
- **Tier:** site theme. This is the theme of one live site, carrying its chrome, origins and page budget.

## Where it comes from

`_layouts/` is the site's own layout set, copied from `corrallib.github.io` and kept identical to it:

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the menu toggle; footer with the author and SSG credits |
| `_layouts/index.html`, `page.html`, `contact.html`, `404.html` | The four page layouts |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Runtime, copied verbatim |

`content/` holds the site's pages as samples, with an English home and 404 translated into French because every gallery theme ships both locales.

## Fidelity gate

The site's CI checks out this repository at a pinned commit and fails when its `_layouts/` differ from `themes/corrallib/_layouts/`. A layout change is made here first, then the site bumps its pin in the same pull request that copies the change.

## Known limits

- **Root-only.** Links and assets are root-absolute, as on the live site. The gallery build re-bases them onto `/corrallib/` (`scripts/rebase_links.py`).
- **English chrome.** The header and footer text is English in both locales, as on the single-language live site.
