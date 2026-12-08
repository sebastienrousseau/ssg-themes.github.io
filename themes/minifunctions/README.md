# minifunctions.com

The production theme of <https://minifunctions.com>: the site of Mini Functions, a Rust library of utility and wrapper functions whose final release is 0.0.13. One base layout with a sticky top bar, a language menu, a logo hero home page, documentation-style content pages and a 404, on rust-orange light and dark tokens gated at WCAG AAA, in four languages.

- **Demo:** <https://themes.static-site-generator.com/minifunctions/>
- **Licence:** MIT
- **Requires:** ssg 0.0.50+ with `[i18n]` (the site builds with the latest release, 0.0.77)
- **Tier:** site theme. This is the theme of one live site, carrying its chrome, origins and page budget.

## Where it comes from

`_layouts/` is the site's own layout set, copied from `minifunctions.github.io` and kept identical to it. It is adapted from [password-generator](../password-generator/), itself adapted from [jspassgen-site](../jspassgen-site/):

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (images from cloudcdn.pro), JSON-LD (`WebSite`, `SoftwareSourceCode`, `Person`, `WebPage`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the menu toggle (Home, Functions, QR codes, About), the language menu and the mode control; footer with library, project and site links |
| `_layouts/index.html`, `page.html`, `404.html` | The three page layouts; the home page lists the six crates the library re-exports |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components (password-generator's, with rust-orange accent tokens); Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Runtime, copied verbatim from jspassgen-site |

`content/` holds the site's pages: home, functions, QR codes and about in English, German (`de/`), Spanish (`es/`) and French (`fr/`), and the 404 page. Every label the layouts print (navigation, language menu, footer, buttons) is a front-matter field, so a page in a new language needs only its front matter; `alt_en`, `alt_de`, `alt_es` and `alt_fr` give the language menu the same page in each language, and `<locale>_current` marks the current one.

`assets/_root/` holds the site's root files: `.well-known/security.txt`, and `service-worker.js`, which retires the service worker of the site's previous (VuePress) build.

## Fidelity gate

The site's CI checks out this repository at a pinned commit and fails when its `_layouts/` differ from `themes/minifunctions/_layouts/`. A layout change is made here first, then the site bumps its pin in the same pull request that copies the change.

## Known limits

- **Root-only.** Links and assets are root-absolute, as on the live site. The gallery build re-bases them onto `/minifunctions/` (`scripts/rebase_links.py`).
- **Images off-site.** The logo and Open Graph card are cloudcdn.pro URLs. The card is `mini-functions/v1/github/github-mini-functions.png` (3021 by 1597); a 1200 by 630 card (`mini-functions/v1/og/home.png`) is not yet uploaded there.
- **No screenshots yet.** `images/` (screenshot, thumbnail, card) is empty: headless Chrome would not run in the session that wrote the theme. Render them with the gallery's screenshot step.
