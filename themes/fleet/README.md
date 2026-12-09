# Fleet

Product site theme for a command-line tool that manages many repositories: cloning, syncing, running commands across them and serving them to coding agents. One base layout with a sticky top bar, a hero home page, documentation-style content pages, a contact form and a 404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/fleet/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site can build from these layouts unchanged and keep its own brand in its own config and front matter.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with disclosure panels and the menu toggle; four-column footer |
| `_layouts/index.html`, `page.html`, `contact.html`, `404.html` | The page layouts |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Menu, panels and colour-scheme runtime |

`content/` holds twenty-one sample pages in English, each with a French translation.

## Branding a site with front matter

The layouts hold no site name, URL or product copy. The template engine
only sees a page's own front matter, so every page sets the site-wide keys
below (the samples show a complete set). The header also has a use-cases panel (`nav_use_case_1..4_*`).

| Keys | Used for |
| --- | --- |
| `brand_name, brand_word` | Site name (feeds, logo alt text, JSON-LD) and the wordmark in the top bar |
| `app_*` | The SoftwareApplication node of the JSON-LD: id, name, description, OS, language, licence URL(s) |
| `repo_url, repo_label` | Source link in the footer, the home page and JSON-LD `codeRepository` |
| `download_url` | JSON-LD `downloadUrl` |
| `docs_url, docs_label` | External manual or docs link (footer, JSON-LD `softwareHelp`) |
| `author_type, author_name, author_url, author_same_as` | The publisher node of the JSON-LD (`Person` or `Organization`) |
| `form_origin` | Origin added to the CSP `form-action` (every page) |
| `form_action` | Contact form endpoint (pages using `contact`) |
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

## Fidelity gate

A site that builds from this theme copies `_layouts/` unchanged and can
fail its CI when its copy differs. A layout change is made here first.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/fleet/` (`scripts/rebase_links.py`).
- **Fixed asset paths.** The top bar and favicon load `logo.svg` from the site root (the theme ships a neutral mark in `assets/_root/logo.svg`), and `og:image` points at `images/screenshot.png` under the site root.
- **English chrome.** Structural header and footer labels are English in both locales; the panel and footer item text comes from front matter and is translated.
- **Form endpoint from front matter.** The contact form posts to `form_action`; the CSP allows `form_origin`. The samples use example.com.
