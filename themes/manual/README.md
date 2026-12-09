# Manual

A multi-page technical guide: an installation guide, a setup handbook or a runbook split across many short pages. One base layout with a sticky top bar, a hero home page with feature cards, guide pages with a grouped section sidebar, breadcrumbs, an in-page contents list and a pager, prose pages and a 404, on green light and dark tokens gated at WCAG AAA with a Display P3 accent.

- **Demo:** <https://themes.static-site-generator.com/manual/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.50+ (built and gated with 0.0.77)
- **Category:** Documentation

The layouts are anonymous: they print no site, product or person. Every brand string comes from front matter, so a site keeps its name, logo, links and copyright holder in its own content and its `_layouts/` stay byte-identical to this theme's.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, Open Graph, icons, feeds, JSON-LD (`WebSite`, author, and a page node typed by `schema_type`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html` | Top bar: brand, menu toggle, up to six section links, the search slot and the System / Light / Dark mode control |
| `_layouts/footer.html` | Site name and note, up to three link columns of six links, the copyright line and the SSG and Skeletonic credit |
| `_layouts/index.html` | Home page: hero with up to three calls to action and an optional illustration, up to nine feature cards, an optional banner and the page body |
| `_layouts/doc.html` | Guide page: section sidebar, breadcrumb, eyebrow, headline, body, previous and next links, and an "On this page" list built from the headings |
| `_layouts/page.html`, `404.html` | Prose page and the not-found page |
| `_layouts/partials/csp.html` | The Content-Security-Policy: own origin, plus `img_origin` for images |
| `_layouts/partials/sidebar.html` | The section sidebar: up to six groups of up to twelve links |
| `_layouts/styles.css`, `skeletonic.min.css` | Gallery token vocabulary (`--bg`, `--surface`, `--ink`, `--accent`, `--line`, ...) in light, dark and a Display P3 block, then components; Skeletonic CSS 3.0.0 core |
| `_layouts/theme-init.js`, `main.js` | Mode restore before first paint; mode control, menu toggle, measured masthead, search slot and the contents list |

## Front matter

Every page carries the site's brand keys; leave a key empty and its element is left out. ssg has no site-wide template variables and no nested front matter, so keep the keys in one file and copy them into every page with a small script (one `key: value` line each), and mark the current links there too.

| Keys | Used for |
| --- | --- |
| `name`, `short_name`, `brand_label`, `logo`, `favicon`, `icon_apple`, `hreflang` | Brand in the header and footer, icons, the hreflang alternate |
| `site_description`, `org_type`, `org_name`, `org_url`, `copyright_year`, `licence_note`, `footer_note` | JSON-LD `WebSite` and author, footer copy |
| `img_origin` | The one extra origin the CSP allows for images (an image CDN) |
| `og_image`, `og_image_width`, `og_image_height`, `og_image_alt` | Absolute Open Graph and Twitter image |
| `nav_1_label` ... `nav_6_label`, `nav_N_url`, `nav_N_cur`, `nav_N_external` | Top-bar links; `nav_N_cur` is ` aria-current="true"` on the current section's link; `nav_N_external: true` marks an off-site link, which then carries `rel="noopener noreferrer"` |
| `foot_a_title`, `foot_a_1_label` ... `foot_a_6_url` (and `foot_b_*`, `foot_c_*`) | Footer link columns |
| `side_label`, `side_G_h`, `side_G_N_label`, `side_G_N_url`, `side_G_N_cur` | The guide sidebar: groups `G` = 1 to 6, links `N` = 1 to 12; `side_G_N_cur` is ` aria-current="page"` on the current page's link |
| `title`, `description`, `schema_type`, `headline`, `eyebrow`, `section`, `section_href`, `prev_href`, `prev_label`, `next_href`, `next_label` | Per-page head, heading, breadcrumb and pager |
| `hero_name`, `hero_text`, `tagline`, `cta_1_label` ... `cta_3_url`, `hero_image` (+ `_width`, `_height`, `_alt`), `features_h`, `f1_icon` ... `f9_details`, `banner_h`, `banner_image` (+ `_width`, `_height`), `banner_alt`, `banner_caption` | The home page |

Guide pages can use three callout blocks, `<div class="callout callout-tip|callout-warning|callout-danger" role="note">`, whose kind is carried by a bold first line as well as by colour, and a closing `<p class="verified-on">` line.

## Sample content

`content/` is a generic guide, "Your Guide" at example.com, for installing and tuning a Linux workstation on a laptop: home, six guide pages in four sidebar groups, two script pages, a changelog, a privacy page and a 404. The hero illustration is a local SVG; the sample has no logo.

## Accessibility

- AAA contrast in light, dark and the system mode, measured from rendered pixels.
- Every target at least 44 by 44 CSS px; the mode control names its state ("Colour theme: Dark").
- Reflows at 320 px: grids collapse to one column, the sidebar follows the article, and code blocks wrap rather than scroll.
- `prefers-reduced-motion`, `prefers-contrast`, `forced-colors` and print styles.

## Fidelity gate

A site using these layouts checks this repository out at a pinned commit in CI and fails when its `_layouts/` differ from `themes/manual/_layouts/`. Change the layouts here first, then run `make theme-sync` in the site and bump its pin.
