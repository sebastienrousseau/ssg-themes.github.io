# Library

Product site theme for a JavaScript library: a hero home page with an install panel, feature and reference pages, a migration guide and a changelog. One base layout with a sticky top bar, a hero home page, documentation-style content pages and a 404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/library/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site can build from these layouts unchanged and keep its own brand in its own config and front matter.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with disclosure panels and the menu toggle; four-column footer |
| `_layouts/index.html`, `page.html`, `404.html` | The page layouts |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Menu, panels and colour-scheme runtime |

`content/` holds fifteen sample pages in English, each with a French translation.

## Branding a site with front matter

The layouts hold no site name, URL or product copy. The template engine
only sees a page's own front matter, so every page sets the site-wide keys
below (the samples show a complete set).

| Keys | Used for |
| --- | --- |
| `brand_name, brand_word` | Site name (feeds, logo alt text, JSON-LD) and the wordmark in the top bar |
| `app_*` | The SoftwareApplication node of the JSON-LD: id, name, description, OS, language, licence URL(s) |
| `repo_url, repo_label` | Source link in the footer, the home page and JSON-LD `codeRepository` |
| `download_url` | JSON-LD `downloadUrl` |
| `docs_url, docs_label` | External manual or docs link (footer, JSON-LD `softwareHelp`) |
| `package_url, package_label` | Package registry link in the footer |
| `author_type, author_name, author_url, author_same_as` | The publisher node of the JSON-LD (`Person` or `Organization`) |
| `nav_feature_N_{path,title,desc}, nav_doc_N_{path,title,desc}` | The header's Features and Docs panels; `path` is relative to the site root, e.g. `features/#capture` |
| `footer_feature_N_{path,label}, footer_doc_N_{path,label}` | Footer Features and Docs columns |
| `copyright_year, copyright_holder, copyright_url, licence_note` | Optional footer copyright line; omitted when `copyright_holder` is unset |
| `footer_tagline` | Sentence before the SSG credit in the footer |

The home page (`layout: "index"`) also sets its section copy: `mock_*`
(the three decorative hero cards), `partners_heading` and `partner_N`,
`feature_heading` and `feature_N_{title,text,link,path}`, `showcase_*`
(the second card grid), `dev_*`, `code_filename` and `code_html` (raw
HTML for the code window), `trust_*` and `metric_N_{label,value}`,
`stats_*`, `stat_N_{label,value}`, `stream_label` and `stream_N`.

## Translating the interface

Every interface string in the layouts has an optional key. A page that
leaves a key unset prints the English default below, so an English site
sets none of them; a translated page sets them in its front matter (the
French samples in `content/fr/` set every one).

| Key | English default |
| --- | --- |
| `link_prefix` | `{{site_path}}`: the prefix of the header, footer and home page links to other pages. A translated page sets its locale's root (`/fr/`) so those links stay in its language; feeds, the sitemap and assets keep the site root. |
| `label_about` | About |
| `label_accessibility` | Accessibility |
| `label_and` | and |
| `label_built_with` | Built with |
| `label_cards_lead` | Each card opens its section on the features page. |
| `label_changelog` | Changelog |
| `label_colophon` | Colophon |
| `label_contact` | Contact |
| `label_contributing` | Contributing |
| `label_docs` | Docs |
| `label_docs_menu` | Docs menu |
| `label_faqs` | FAQ |
| `label_features` | Features |
| `label_features_menu` | Features menu |
| `label_getting_started` | Getting started |
| `label_home` | `{{brand_name}} home` |
| `label_home_page` | Go to the home page |
| `label_in_numbers` | In numbers |
| `label_install` | Install |
| `label_menu` | Menu |
| `label_migrate` | Migrate |
| `label_nav` | Primary |
| `label_privacy` | Privacy |
| `label_project` | Project |
| `label_read_guide` | Read the getting started guide |
| `label_security` | Security |
| `label_see_features` | See what it does |
| `label_site` | Site |
| `label_sitemap` | Sitemap |
| `label_skip` | Skip to main content |
| `label_start` | Get started |
| `label_terms` | Terms |
| `label_theme` | Theme |
| `label_theme_dark` | Dark |
| `label_theme_light` | Light |
| `label_theme_system` | System |
| `label_what_it_does` | What it does |

## Fidelity gate

A site that builds from this theme copies `_layouts/` unchanged and can
fail its CI when its copy differs. A layout change is made here first.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/library/` (`scripts/rebase_links.py`).
- **Logo.** The top bar and favicon show the theme mark from `assets/marks/`; set `logo_url` to an SVG to use the site's own logo in both instead.
- **Fixed asset paths.** `og:image` points at `images/screenshot.png` under the site root.
- **Generator-injected English.** The search panel the generator adds (its button, placeholder and key hints) and the label it gives scrollable tables are English on every page; the theme cannot translate them.
