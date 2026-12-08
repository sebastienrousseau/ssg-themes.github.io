# password-generator.pro

The production theme of <https://password-generator.pro>: the product site for Password Generator Pro, a free, open-source desktop password generator for macOS, Linux and Windows. One base layout with a sticky top bar, a language menu, a logo hero home page, documentation-style content pages and a 404, on blue light and dark tokens gated at WCAG AAA, in four languages.

- **Demo:** <https://themes.static-site-generator.com/password-generator/>
- **Licence:** MIT
- **Requires:** ssg 0.0.50+ with `[i18n]` (the site builds with the latest release, 0.0.77)
- **Tier:** site theme. This is the theme of one live site, carrying its chrome, origins and page budget.

## Where it comes from

`_layouts/` is the site's own layout set, copied from `password-generator.github.io` and kept identical to it. It is adapted from [jspassgen-site](../jspassgen-site/):

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (images from cloudcdn.pro), JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the menu toggle, the language menu and the mode control; footer with project links and credits |
| `_layouts/index.html`, `page.html`, `404.html` | The three page layouts |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Runtime, copied verbatim from jspassgen-site |

`content/` holds the site's pages: home and about in English, German (`de/`), Spanish (`es/`) and French (`fr/`), and the 404 page. Every label the layouts print (navigation, language menu, footer, buttons) is a front-matter field, so a page in a new language needs only its front matter; `alt_en`, `alt_de`, `alt_es` and `alt_fr` give the language menu the same page in each language, and `<locale>_current` marks the current one.

`assets/_root/` holds the site's root files: `.well-known/security.txt`, and `service-worker.js`, which retires the service worker of the site's previous (VuePress) build.

## Fidelity gate

The site's CI checks out this repository at a pinned commit and fails when its `_layouts/` differ from `themes/password-generator/_layouts/`. A layout change is made here first, then the site bumps its pin in the same pull request that copies the change.

## Known limits

- **Root-only.** Links and assets are root-absolute, as on the live site. The gallery build re-bases them onto `/password-generator/` (`scripts/rebase_links.py`).
- **Images off-site.** The logo and Open Graph card are cloudcdn.pro URLs; the card (`password-generator-pro/v1/og/home.png`) is not yet uploaded there.
- **No screenshots yet.** `images/` (screenshot, thumbnail, card) is empty: headless Chrome would not run in the session that wrote the theme. Render them with the gallery's screenshot step.
