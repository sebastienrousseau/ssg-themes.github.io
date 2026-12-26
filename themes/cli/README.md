# CLI

Product site theme for a command-line tool that manages many repositories: cloning, syncing, running commands across them and serving them to coding agents. One base layout with a sticky top bar, a hero home page, documentation-style content pages, a contact form and a 404, on light and dark tokens gated at WCAG AAA.

The look is terminal-native: the Bubble Tea violets as the accent (buttons, links, focus), pink for selection, green, amber and red for status, and terminal panes drawn like a TUI (rounded border, title chip, coloured status words), dark in both colour schemes. Spacing, type and layout proportions come from the golden ratio (`--phi`, `--space-*`, `--step-*`, `--measure`, `--wide`).

- **Demo:** <https://themes.static-site-generator.com/cli/>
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
| `app_*` | The `SoftwareSourceCode` node of the JSON-LD: id, name, description, OS, language, licence URL(s) |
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
(the three decorative hero cards of the earlier home), `partners_heading` and `partner_N`,
`feature_heading` and `feature_N_{title,text,link,path}`, `showcase_*`
(the second card grid), `dev_*`, `code_filename` and `code_html` (raw
HTML for the code window), `trust_*` and `metric_N_{label,value}`,
`stats_*`, `stat_N_{label,value}`, `stream_label` and `stream_N`.

## Command-line layout (opt-in)

Three keys switch on the command-line layout the demo uses. A site that
sets none of them renders exactly as before.

| Key | Effect |
| --- | --- |
| `nav_install_label`, `nav_install_href` | Header with four labels (Features, Docs, Changelog, FAQ), a source link (`repo_url`) and one Install action, e.g. `"Install v2.4.0"` and `"getting-started/#install"`. Also switches the footer to Product, Docs, Community and Legal (the Licence link is `app_license_url`). Set on every page. |
| `install_command` | Home page (`layout: "index"`): release pill, headline, tabbed install one-liners with copy buttons, a terminal showing real command output, five jobs as a bento grid, the safety model as `prune` output, the latest release, four docs entry points, requirements, questions and a closing install line. Keys: `release_*`, `install_*`, `install_2_*`, `install_3_*`, `install_cta`, `docs_cta`, `hero_facts`, `term_*`, `jobs_*`, `job_N_{verb,title,text,code,path,link}`, `job_1_out`, `job_2_out`, `safe_*`, `docs_heading`, `docs_lead`, `doc_N_{kind,title,text,path}`, `req_*`, `closing_*`. The page body is the questions band, written as the shared FAQ section (`section.faq` with `details.faq-item`). `term_html`, `safe_term_html` and `job_N_out` are raw HTML (spans `t-p`, `t-ok`, `t-dim`, `t-key`, `t-warn`, `t-err`, `t-title`, `t-sel`). |
| `proof_heading` | Optional proof band after the jobs: `proof_heading`, `proof_lead`, `proof_1` to `proof_6` (organisation names) and an optional `proof_badge` label. Without `proof_heading` the band is not rendered. The gallery fills it with placeholder names under a "Sample" badge; a real site lists organisations that agreed to be named. |
| `docs_nav` | Documentation page (`layout: "page"`): a section menu in four groups, breadcrumbs with `BreadcrumbList` JSON-LD (`crumb_label`; translated pages set `crumb_locale`, e.g. `"fr/"`), a last-updated line, `edit_url` and `issue_url` links and `prev_*` / `next_*` links. `cur_start`, `cur_examples`, `cur_benchmarks`, `cur_architecture`, `cur_security`, `cur_reference`, `cur_mcp` or `cur_changelog` marks the current entry. |
| `app_price_currency` | Adds a free `Offer` to the `SoftwareSourceCode` JSON-LD. |

New interface labels for translated pages: `label_product`,
`label_community`, `label_legal`, `label_licence`, `label_copy`,
`label_copied`, `label_docs_title`, `label_group_start`,
`label_group_guides`, `label_group_concepts`, `label_group_reference`,
`label_breadcrumb`, `label_crumb_home`, `label_updated`, `label_edit`,
`label_report`, `label_pager`, `label_prev`, `label_next`.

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
| `label_compare` | Compare |
| `label_contact` | Contact |
| `label_contributing` | Contributing |
| `label_docs` | Docs |
| `label_docs_menu` | Docs menu |
| `label_faqs` | FAQ |
| `label_features` | Features |
| `label_features_menu` | Features menu |
| `label_form_email` | Email |
| `label_form_email_hint` | Used only to reply to you. |
| `label_form_message` | Message |
| `label_form_name` | Your name |
| `label_form_send` | Send message |
| `label_getting_started` | Getting started |
| `label_home` | `{{brand_name}} home` |
| `label_home_page` | Go to the home page |
| `label_in_numbers` | In numbers |
| `label_install` | Install |
| `label_menu` | Menu |
| `label_nav` | Primary |
| `label_privacy` | Privacy |
| `label_project` | Project |
| `label_read_guide` | Read the getting started guide |
| `label_security` | Security |
| `label_site` | Site |
| `label_sitemap` | Sitemap |
| `label_skip` | Skip to main content |
| `label_start` | Get started |
| `label_terms` | Terms |
| `label_theme` | Theme |
| `label_theme_dark` | Dark |
| `label_theme_light` | Light |
| `label_theme_system` | System |
| `label_use_cases` | Use cases |
| `label_use_cases_menu` | Use cases menu |
| `label_what_it_does` | What it does |

## Fidelity gate

A site that builds from this theme copies `_layouts/` unchanged and can
fail its CI when its copy differs. A layout change is made here first.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/cli/` (`scripts/rebase_links.py`).
- **Logo.** The top bar and favicon show the theme mark from `assets/marks/`; set `logo_url` to an SVG to use the site's own logo in both instead.
- **Fixed asset paths.** `og:image` points at `images/screenshot.png` under the site root.
- **Generator-injected English.** The search panel the generator adds (its button, placeholder and key hints) and the label it gives scrollable tables are English on every page; the theme cannot translate them.
- **Form endpoint from front matter.** The contact form posts to `form_action`; the CSP allows `form_origin`. The samples use example.com.
