# Accounting

A product-site theme for a bank-statement parser library, on the Fintech
theme's design: a mega-menu top bar with a Developers panel, a product home page
(hero with an install command, a terminal window of CLI commands,
capability tiles, the package suite and an about briefing), long-form
content pages and a 404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/accounting/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site builds from these layouts and keeps
  its own brand in its own front matter and content, never in the theme.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD (`WebSite`, publisher, `SoftwareApplication`, `WebPage`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the Developers panel; footer with link columns, the mode and motion controls and the copyright line |
| `_layouts/index.html` | The product home page |
| `_layouts/page.html` | A content page with a review date and a "Save page" bookmark button |
| `_layouts/404.html` | The not-found page |
| `_layouts/styles.css`, `main.js`, `theme-init.js` | The Fintech theme's stylesheet and scripts; the `@font-face` URLs are relative to the stylesheet |
| `_layouts/accounting-prism.css`, `accounting-prism.js` | The product-site components layered on the Fintech design (copy buttons, tables, bookmarks) |

`content/` holds English sample pages for a fictional library ("Your
library", CLI `yourlib`). `assets/_root/` holds the files the layouts load
from the site root: the Inter and JetBrains Mono subsets (SIL Open Font
License 1.1) and a sample `security.txt`. The only image, the social card,
loads from cloudcdn.pro, which the CSP allows for `img-src`.

## Branding a site

The layouts carry no names, domains or links of their own. The template
engine only sees a page's own front matter, so a site sets these keys on
every page:

| Key | Used for |
| --- | --- |
| `brand_name` | Header wordmark, feed titles, JSON-LD names, suite labels |
| `site_origin` | JSON-LD `@id` and `url` prefix, without a trailing slash |
| `social_image`, `social_image_alt` | `og:image`, `twitter:image` and their alt text |
| `icon_url`, `touch_icon_url` | Optional SVG favicon and Apple touch icon; omitted when unset |
| `publisher_type`, `publisher_name`, `publisher_url` | The JSON-LD publisher (`Person` or `Organization`) |
| `app_id`, `app_description`, `app_language`, `app_license` | The `SoftwareApplication` node; `app_license` is raw JSON (a URL string or an array) |
| `repo_url`, `repo_label`, `package_url`, `package_label` | Source and package links in the footer, JSON-LD and home page |
| `footer_status`, `copyright_year`, `copyright_url`, `copyright_holder`, `licence_note` | The footer status and copyright lines |
| `bookmark_key` | The `localStorage` key of the "Save page" button (pages using `page`) |

The home page (`layout: index`) also sets its copy: `hero_eyebrow`,
`hero_title`, `hero_title_muted`, `hero_lead`, `install_command`,
`spec_line`; `dev_eyebrow`, `dev_title`, `dev_title_muted`, `dev_lead`;
`cmd1_name`, `cmd1_label`, `cmd1` (and `cmd2_*`, `cmd3_*`); `cap_eyebrow`,
`cap_title`, `cap1_eyebrow`, `cap1_title`, `cap1_body` (to `cap6_*`);
`suite_title`, `suite_title_muted`, `suite_lead`, `suite1_eyebrow`,
`suite1_name`, `suite1_body`, `suite1_url`, `suite1_link` (to `suite3_*`)
and `suite_cta`. Keys rendered raw (`hero_lead`, `dev_lead`, `cmd1` to
`cmd3`, `cap1_body` to `cap6_body`, `suite_lead`) may hold inline HTML.
`content/index.md` sets every key and is the reference.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build
  re-bases them onto the theme's sub-path (`scripts/rebase_links.py`).
- **English only.**
- **Fixed navigation.** The header and footer link to `/features/`,
  `/getting-started/`, `/camt-053/`, `/documentation/`, `/ecosystem/`,
  `/security/`, `/accessibility/` and `/privacy/`; a site keeps those pages.
