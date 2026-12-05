# jspassgen.com

The production theme of <https://jspassgen.com>: the product site for jspassgen, a password and passphrase generator for Node.js, as a command-line tool and a library. One base layout with a sticky top bar, a hero home page, documentation-style content pages and a 404, on light and dark tokens gated at WCAG AAA.

This is not the gallery's [jspassgen](../jspassgen/) theme, which is a separate design.

- **Demo:** <https://themes.static-site-generator.com/jspassgen-site/>
- **Licence:** MIT
- **Requires:** ssg 0.0.50+ (the site builds with the latest release)
- **Tier:** site theme. This is the theme of one live site, carrying its chrome, origins and page budget.

## Where it comes from

`_layouts/` is the site's own layout set, copied from `jspassgen.github.io` and kept identical to it:

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the menu toggle; footer with the author and SSG credits |
| `_layouts/index.html`, `page.html`, `404.html` | The three page layouts |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Runtime, copied verbatim |

`content/` holds the site's fifteen pages as English samples, each with a French translation, because every gallery theme ships both locales.

## Fidelity gate

The site's CI checks out this repository at a pinned commit and fails when its `_layouts/` differ from `themes/jspassgen-site/_layouts/`. A layout change is made here first, then the site bumps its pin in the same pull request that copies the change.

## Known limits

- **Root-only.** Links and assets are root-absolute, as on the live site. The gallery build re-bases them onto `/jspassgen-site/` (`scripts/rebase_links.py`).
- **English chrome.** The header and footer text is English in both locales, as on the single-language live site.
