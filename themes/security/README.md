# Security

A product site for a passwordless security tool. One base layout with a fixed top bar, a home page with the mark and the brand word, three bento feature cards, three linked deep-dive cards, an FAQ of `<details>` items and a download call to action, a guide page and a 404, with one bright accent on flat light and dark grounds, gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/security/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.50+ (built and gated with 0.0.77)
- **Category:** Developer Tools

The layouts are anonymous: they print no site, product or person. Every brand string comes from front matter, so a site keeps its name, mark, links, product facts and copyright holder in its own content, and its `_layouts/` stay byte-identical to this theme's.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (images from `img_origin`), Open Graph image, JSON-LD (`WebSite`, the author, `SoftwareApplication`, `WebPage`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html` | Fixed top bar: brand word, the search slot, the System / Light / Dark mode control and an optional source-code link |
| `_layouts/footer.html` | Copyright line with an optional licence link, and the "Made with Static Site Generator" link with a sitemap link |
| `_layouts/index.html` | The home page: hero, three feature cards, three deep-dive cards, up to six FAQ items, and a download section whose copy is the page body |
| `_layouts/page.html`, `404.html` | A prose page and the 404 |
| `_layouts/styles.css` | Gallery token vocabulary (`--bg`, `--surface`, `--ink`, `--accent`, `--line`, ...) in light, dark and a Display P3 block, then components; system fonts only |
| `_layouts/theme-init.js`, `main.js` | Mode restore before first paint; the mode control and the search slot |

## Front matter

Each page carries the site's brand keys; ssg gives layouts no site-wide globals, so a small script that writes the same keys into every page keeps them in step. Leave an optional key empty and its element is left out.

| Keys | Used for |
| --- | --- |
| `name`, `brand_name`, `brand_dot`, `label_home` | Site name in the head and feeds; the brand word and its accent-coloured suffix |
| `logo`, `logo_type`, `touch_icon`, `banner`, `banner_local`, `banner_alt`, `img_origin` | Icon, touch icon, Open Graph image as an absolute URL or a path on the site, and the extra image host the CSP allows |
| `repo_url`, `repo_label` | The source-code link in the top bar and `codeRepository` |
| `org_type`, `org_name`, `org_url`, `copyright_years`, `licence_lead`, `licence_label`, `licence_url` | The author node, the copyright line and the licence sentence |
| `slug_made_with`, `label_made_with` | Path (after the site root) and text of the footer credit link; they default to `made-with-static-site-generator/` and "Made with Static Site Generator" |
| `app_name`, `app_description`, `app_category`, `app_os`, `app_license` | The `SoftwareApplication` node |
| `label_skip`, `label_nav`, `label_theme`, `label_theme_light`, `label_theme_dark`, `label_theme_system`, `label_sitemap` | Every label the chrome prints |
| `label_search`, `search_placeholder`, `search_close`, `search_navigate`, `search_open`, `search_none`, `search_none_for` (`{q}` = the query), `search_count_one`, `search_count` (`{n}` = the count) | The generator search widget's labels and result messages, applied by `main.js` in the page language |
| `translation_key`, `home_rel`, `lang_code`, `lang_change`, `label_langs`, `en_current`, `fr_current` | Pairs an English page with its French one (`content/fr/`, under `/fr/`); `home_rel` is `""` in English and `"fr/"` in French and prefixes the home and credit links; the rest drive the shared language selector |
| `hero_mark`, `hero_mark_alt`, `hero_kicker`, `hero_lead`, `cta_primary`, `cta_primary_href`, `cta_secondary` | The home hero. The mark should be a single dark colour: it is inverted in dark mode |
| `features_title`, `feature_N_title`, `feature_N_html` (N = 1 to 3) | Feature cards |
| `dives_title`, `dive_N_tag`, `dive_N_title`, `dive_N_href`, `dive_N_html` | Deep-dive cards |
| `faq_title`, `faq_N_q`, `faq_N_html` (N = 1 to 6) | FAQ items; an item without a question is left out |
| `download_title`, `download_primary`, `download_primary_href`, `download_secondary`, `download_secondary_href` | The download section |
| `title`, `description`, `eyebrow`, `headline`, `subtitle`, `cta_home` | Per-page head and heading |

Keys ending in `_html` are printed unescaped, so they may hold inline markup such as `<code>`; every other key is escaped.

## Sample content

`content/` describes a sample tool called Security (at example.com): the home page, a guide page and the 404. The header, the hero heading and the favicon show the theme mark (`assets/marks/`) unless `logo` or `hero_mark` is set, and its Open Graph image is the theme screenshot (`banner_local`).

## Accessibility

- AAA contrast in light, dark and the system mode, measured from rendered pixels; flat colours and an opaque top bar, so every text run has one ground.
- Every standalone link and control at least 44 by 44 CSS px; the mode control names its state.
- Reflows at 320 px; code blocks wrap rather than scroll.
- `prefers-reduced-motion`, `forced-colors` and print styles.

## Fidelity gate

A site using these layouts checks this repository out at a pinned commit in CI and fails when its `_layouts/` differ from `themes/security/_layouts/`. Change the layouts here first, then run `make theme-sync` in the site and bump its pin.
