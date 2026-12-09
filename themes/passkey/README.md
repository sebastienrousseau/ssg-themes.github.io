# Passkey

A theme for a multilingual password app: one base layout with a sticky top bar, a language menu, a hero home page with a feature grid, documentation-style content pages and a 404, on blue light and dark tokens gated at WCAG AAA, in English, German, Spanish and French.

- **Demo:** <https://themes.static-site-generator.com/passkey/>
- **Licence:** MIT (layouts, styles, scripts and sample content)
- **Requires:** ssg 0.0.50+ with `[i18n]`
- **Tier:** site theme. A live site builds from these layouts and keeps them byte-identical; its brand lives in its own `ssg.toml` and front matter, never in the theme.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (images from cloudcdn.pro only), JSON-LD (`WebSite`, `SoftwareApplication`, `Person`, `WebPage`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the wordmark, the menu toggle, the language menu and the mode control; footer with application, project and site links |
| `_layouts/index.html` | Home: hero with an optional image, a platform row, a four-card feature grid and the page body with download and source buttons |
| `_layouts/page.html`, `404.html` | Content pages and the not-found page |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Menu, language menu and mode control; the pre-paint theme script |

`content/` holds a sample app ("Your App"): home, about and 404 in English, German (`de/`), Spanish (`es/`) and French (`fr/`). `assets/_root/` holds a sample `.well-known/security.txt` and a `service-worker.js` that retires a worker an earlier build of a site may have registered.

## Branding a site with front matter

The layouts read only the page's own front matter, so a site sets these keys on every page (all of them render `base.html`, `header.html` and `footer.html`):

| Key | Used for |
| --- | --- |
| `brand_name` | `WebSite` name in JSON-LD and the RSS link title |
| `brand_word`, `brand_word_accent` | The header wordmark; the accent part is printed in the accent colour |
| `logo_url`, `logo_width`, `logo_height` | Optional header logo; without `logo_url` the link is named by a visually hidden `label_home` |
| `favicon_url` | Optional SVG favicon |
| `og_image_url`, `og_image_width`, `og_image_height` | Optional Open Graph and Twitter card image |
| `software_name`, `software_description`, `software_os`, `license_json` | The `SoftwareApplication` node; `license_json` is a raw JSON value, for example `["https://opensource.org/licenses/MIT"]` |
| `author`, `author_url`, `author_same_as` | The `Person` node (`author` is also a schema field) |
| `download_url`, `repo_url`, `issues_url`, `contributing_url`, `security_url`, `site_repo_url` | Header download link, home buttons and footer links |
| `copyright_years`, `copyright_holder`, `copyright_url` | The footer copyright line |

The home page also sets `hero_image_url`, `hero_image_alt`, `hero_image_width` and `hero_image_height` (optional; the sample uses a stock photo, a live site its logo). Every visible label (navigation, language menu, footer, buttons) is a front-matter field too, so a page in a new language needs only its front matter; `alt_en`, `alt_de`, `alt_es` and `alt_fr` give the language menu the same page in each language, and `<locale>_current` marks the current one.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/passkey/` (`scripts/rebase_links.py`).
- **Images off-site.** Every image is a cloudcdn.pro URL; the CSP allows `img-src 'self' data: https://cloudcdn.pro` and nothing else off-site.
