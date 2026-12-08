# hshlib.com

The production theme of <https://hshlib.com>: the product site for hsh, a password hashing library for Rust (Argon2id, bcrypt, scrypt and PBKDF2 behind one policy, rehash on login, a versioned pepper and a FIPS 140-3 mode). One base layout with a sticky top bar, a hero home page, documentation-style content pages, a contact form and a 404, on light and dark tokens gated at WCAG AAA. The design is derived from the suite's cipher theme.

- **Demo:** <https://themes.static-site-generator.com/hshlib/>
- **Licence:** MIT (cipher's licence is in `LICENSES/`)
- **Requires:** ssg 0.0.50+ (the site builds with the latest release)
- **Tier:** site theme. This is the theme of one live site, carrying its chrome, origins and page budget.

## Where it comes from

`_layouts/` is the site's own layout set, copied from `hshlib.github.io` and kept identical to it:

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (images also from cloudcdn.pro), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the release badge, search and mode control; footer with the author and SSG credits |
| `_layouts/index.html`, `page.html`, `contact.html`, `404.html` | The four page layouts |
| `_layouts/styles.css`, `skeletonic.min.css` | cipher's tokens and components with the hsh accent; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | cipher's runtime: navigation, mode toggle, search and FAQ (its password generator is left out) |

`content/` holds the site's seventeen pages as English samples. `assets/_root/` is published onto the theme root: `/.well-known/security.txt` and `/images/screenshot.png`, the fallback Open Graph image `base.html` names.

## Fidelity gate

The site's CI checks out this repository at a pinned commit and fails when its `_layouts/` differ from `themes/hshlib/_layouts/`. A layout change is made here first, then the site bumps its pin in the same pull request that copies the change (`make theme-sync THEME_DIR=<ssg-themes>/themes/hshlib`).

## Known limits

- **Root-only.** Links and assets are root-absolute, as on the live site. The gallery build re-bases them onto `/hshlib/` (`scripts/rebase_links.py`).
- **English only.** The site is single-language; no French translations ship yet.
- **Live form.** The contact form posts to the site's Formspree endpoint, as on the live site.
- **Release facts in the chrome.** The header badge and the home page's "In numbers" block name hsh 0.0.14; they change with the library's releases.
- **Screenshot.** `images/` was rendered before the badge moved from 0.0.10 to 0.0.14; re-render it with the site's `make screenshot`.
