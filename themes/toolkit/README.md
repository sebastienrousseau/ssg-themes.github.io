# Toolkit

A documentation theme for a utility library: one base layout with a sticky top bar, a language menu, a hero home page with a row of modules and a feature grid, documentation-style content pages and a 404, on rust-orange light and dark tokens gated at WCAG AAA, in English, German, Spanish and French. It is adapted from the [Passkey](../passkey/) theme and uses the same front-matter keys wherever the layouts match.

- **Demo:** <https://themes.static-site-generator.com/toolkit/>
- **Licence:** MIT (layouts, styles, scripts and sample content)
- **Requires:** ssg 0.0.50+ with `[i18n]`
- **Tier:** site theme. A live site builds from these layouts and keeps them byte-identical; its brand lives in its own `ssg.toml` and front matter, never in the theme.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (images from cloudcdn.pro only), JSON-LD (`WebSite`, `SoftwareSourceCode`, `Person`, `WebPage`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the wordmark, the menu toggle (Home, Functions, QR codes, About), the language menu and the mode control; footer with library, project and site links |
| `_layouts/index.html` | Home: hero with an optional image, a row of six modules, a four-card feature grid and the page body with buttons |
| `_layouts/page.html`, `404.html` | Content pages and the not-found page |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components (Passkey's, with rust-orange accent tokens); Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Menu, language menu and mode control; the pre-paint theme script |

`content/` holds a sample library ("Toolkit", with placeholder package names such as `your-library`): home, functions, QR codes and about in English, German (`de/`), Spanish (`es/`) and French (`fr/`), and the 404 page. `assets/_root/` holds a sample `.well-known/security.txt` and a `service-worker.js` that retires a worker an earlier build of a site may have registered.

## Branding a site with front matter

The layouts read only the page's own front matter, so a site sets these keys on every page (all of them render `base.html`, `header.html` and `footer.html`):

| Key | Used for |
| --- | --- |
| `brand_name` | `WebSite` name in JSON-LD and the RSS link title |
| `brand_word`, `brand_word_accent` | The header wordmark; the accent part is printed in the accent colour |
| `logo_url`, `logo_width`, `logo_height` | Optional header logo; without `logo_url` the link is named by a visually hidden `label_home` |
| `favicon_url` | Optional SVG favicon |
| `og_image_url`, `og_image_width`, `og_image_height` | Optional Open Graph and Twitter card image |
| `software_name`, `software_description`, `software_language`, `software_platform`, `software_version`, `license_json` | The `SoftwareSourceCode` node; `license_json` is a raw JSON value, for example `["https://opensource.org/licenses/MIT"]` |
| `author`, `author_url`, `author_same_as` | The `Person` node (`author` is also a schema field) |
| `docs_url`, `package_url`, `package_label`, `repo_url`, `releases_url`, `readme_url`, `site_repo_url` | Home buttons and footer links |
| `copyright_years`, `copyright_holder`, `copyright_url` | The footer copyright line |

The home page also sets `crate_one` to `crate_six` (the six names in the module row, under `crates_label`) and, optionally, `hero_image_url`, `hero_image_alt`, `hero_image_width` and `hero_image_height` (the sample uses a stock photo, a live site its logo). Every visible label is a front-matter field too, so a page in a new language needs only its front matter; `alt_en`, `alt_de`, `alt_es` and `alt_fr` give the language menu the same page in each language, and `<locale>_current` marks the current one.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/toolkit/` (`scripts/rebase_links.py`).
- **Images off-site.** Every image is a cloudcdn.pro URL; the CSP allows `img-src 'self' data: https://cloudcdn.pro` and nothing else off-site.
