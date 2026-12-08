# static-site-generator.com

The production theme of <https://static-site-generator.com>: the product site of Static Site Generator (ssg), the Rust static site generator that checks what it builds, and is built with it. The Velocity layout set with its accent taken from the terracotta of the ssg logo: one base layout with a sticky top bar and ssg's search slot, a hero home page with the commands and release numbers, documentation-style content pages, a contact form and a 404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/static-site-generator/>
- **Licence:** MIT (Velocity, from this repository, is MIT too)
- **Requires:** ssg 0.0.50+ (the site builds with the latest release)
- **Tier:** site theme. This is the theme of one live site, carrying its chrome, origins and page budget.

## Where it comes from

`_layouts/` is the site's own layout set, copied from `static-site-generator.github.io` and kept identical to it:

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the menu toggle, search slot and mode control; footer with the author and SSG credits |
| `_layouts/index.html`, `page.html`, `contact.html`, `404.html` | The four page layouts |
| `_layouts/styles.css`, `skeletonic.min.css` | Velocity's tokens and components with the ssg accent; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Runtime, copied verbatim |

`content/` holds the site's sixteen pages and its 404 as English samples. The theme is single-locale, as the live site is.

## Images

The favicon, touch icon and default social card come from `cloudcdn.pro/static-site-generator/v1/`, as every image on the live site does; the page CSP's `img-src` names that host. The site renders one social card per page at build time; the gallery build keeps the default card.

## Fidelity gate

The site's CI checks out this repository at a pinned commit and fails when its `_layouts/` differ from `themes/static-site-generator/_layouts/`. A layout change is made here first, then the site bumps its pin in the same pull request that copies the change.

## Known limits

- **Root-only.** Links and assets are root-absolute, as on the live site. The gallery build re-bases them onto `/static-site-generator/` (`scripts/rebase_links.py`).
- **English only.** No French samples: the live site is English-only.
- **Live form.** The contact form posts to the site's Formspree endpoint, as on the live site.
