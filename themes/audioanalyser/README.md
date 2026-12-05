# audioanalyser.pro

The production theme of <https://audioanalyser.pro>: the product site for Audio Analyser, a Python command-line tool that records audio, transcribes it with Azure AI Speech, analyses the text with Azure AI Language and writes recommendations with a choice of language model. One base layout with a sticky top bar, a hero home page, documentation-style content pages, a contact form and a 404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/audioanalyser/>
- **Licence:** MIT
- **Requires:** ssg 0.0.50+ (the site builds with the latest release)
- **Tier:** site theme. This is the theme of one live site, carrying its chrome, origins and page budget.

## Where it comes from

`_layouts/` is the site's own layout set, copied from `audioanalyser.github.io` and kept identical to it:

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the menu toggle; footer with the author and SSG credits |
| `_layouts/index.html`, `page.html`, `contact.html`, `404.html` | The four page layouts |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Runtime, copied verbatim |

`content/` holds the site's sixteen pages as English samples, each with a French translation, because every gallery theme ships both locales.

## Fidelity gate

The site's CI checks out this repository at a pinned commit and fails when its `_layouts/` differ from `themes/audioanalyser/_layouts/`. A layout change is made here first, then the site bumps its pin in the same pull request that copies the change.

## Known limits

- **Root-only.** Links and assets are root-absolute, as on the live site. The gallery build re-bases them onto `/audioanalyser/` (`scripts/rebase_links.py`).
- **English chrome.** The header and footer text is English in both locales, as on the single-language live site.
- **Live form.** The contact form posts to the site's Formspree endpoint, as on the live site.
