# Specification

A documentation site for a developer library. One base layout with a sticky top bar, a hero home page with a code terminal, documentation-style guide and reference pages, a grouped FAQ, a contact form, an offline page and a 404, on terracotta-on-parchment light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/specification/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.50+ (built and gated with 0.0.77)
- **Category:** Documentation

The layouts are anonymous: they print no site, product or person. Every brand string comes from front matter, so a site keeps its name, logo, links and copyright holder in its own content and its `_layouts/` stay byte-identical to this theme's.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, Open Graph, icons, JSON-LD (`SoftwareSourceCode`, `WebSite`, `WebPage`), `{{> header}}`, main region, `{{> footer}}`, scripts; `meta_robots` and `hreflang` blocks a layout can override |
| `_layouts/header.html` | Top bar: brand, menu toggle, up to five links and a call to action, the search slot, and the System / Light / Dark mode control |
| `_layouts/footer.html` | Brand, tagline and copyright line; up to three link columns of five links; the "Made with Static Site Generator" link |
| `_layouts/index.html` | Home page: the body is the page's own sections (hero, trust strip, image cards, feature cells, pipeline steps, terminal, FAQ, closing call) |
| `_layouts/page.html`, `faqs.html`, `contact.html` | Documentation pages with a breadcrumb, eyebrow, headline and lead |
| `_layouts/offline.html`, `404.html` | `noindex` pages; `404.html` also empties `hreflang` |
| `_layouts/styles.css`, `skeletonic.min.css` | Gallery token vocabulary (`--bg`, `--surface`, `--ink`, `--accent`, `--line`, ...) in light, dark and a Display P3 block, then components; Skeletonic CSS 3.0.0 core |
| `_layouts/theme-init.js`, `main.js` | Mode restore before first paint; mode control, navigation drawer, search slot and the FAQ filter |

## Front matter

Each page carries the site's brand keys. Leave a key empty and its element is left out.

| Keys | Used for |
| --- | --- |
| `name`, `logo`, `icon_png`, `icon_apple`, `theme_color`, `locale` | Brand in the header and footer, icons, `og:site_name`, `og:locale` |
| `img_origin`, `form_origin` | Extra origins the CSP allows for images and for the contact form (`connect-src`, `form-action`) |
| `nav_1_label` ... `nav_5_label`, `nav_N_url`, `nav_cta_label`, `nav_cta_url` | Header links and the call to action |
| `foot_a_title`, `foot_a_1_label` ... `foot_a_5_url` (and `foot_b_*`, `foot_c_*`) | Footer link columns |
| `slug_made_with`, `label_made_with` | Path (after the site root) and text of the footer credit link; they default to `made-with-static-site-generator/` and "Made with Static Site Generator" |
| `language`, `translation_key`, `lang_code`, `lang_change`, `label_langs`, `en_current`, `fr_current`, `home_rel` | Page language, the hreflang pair and the language selector; `home_rel` is the locale's home under the site root (`fr/` on French pages) |
| `label_skip`, `label_menu`, `label_nav`, `label_theme`, `label_theme_system`, `label_theme_light`, `label_theme_dark`, `label_breadcrumb`, `label_home`, `label_table`, `label_table_scroll` | Interface text in the header, breadcrumb and table regions; English when absent |
| `label_search`, `label_search_placeholder`, `label_search_close`, `label_search_navigate`, `label_search_open`, `label_search_none`, `label_search_none_for` (`%q`), `label_search_count_one`, `label_search_count` (`%n`), `label_key_escape`, `label_key_enter` | Relabel the generator's search button and dialog; left English when absent |
| `tagline`, `org_type`, `org_name`, `org_url`, `copyright_year`, `licence_note` | Footer copy and the JSON-LD author |
| `software_name`, `software_language`, `software_runtime`, `software_repo`, `software_version`, `software_licence` | The `SoftwareSourceCode` node |
| `title`, `description`, `permalink`, `banner`, `eyebrow`, `headline`, `lead` | Per-page head and heading |

Internal links in the layouts use `{{site_path}}`, so the theme works at a host root or under a path.

## Sample content

`content/` documents a sample library called Specification (crate `yourlib`, at example.com): home, getting started, formats, reference, FAQ, contact, about, security, changelog, privacy, offline and 404, in English (`content/`) and French (`content/fr/`, translated slugs such as `a-propos`, `premiers-pas`, `securite`). Page photographs are stock images on cloudcdn.pro; the sample has no logo.

## Accessibility

- AAA contrast in light, dark and the system mode, measured from rendered pixels.
- Every target at least 44 by 44 CSS px; the mode control names its state ("Colour theme: Dark").
- Reflows at 320 px: code blocks and terminals wrap rather than scroll; wide tables sit in a scroll region.
- `prefers-reduced-motion`, `forced-colors` and print styles.

## Fidelity gate

A site using these layouts checks this repository out at a pinned commit in CI and fails when its `_layouts/` differ from `themes/specification/_layouts/`. Change the layouts here first, then run `make theme-sync` in the site and bump its pin.
