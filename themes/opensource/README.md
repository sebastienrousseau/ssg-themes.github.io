# Opensource

A theme for an open-source project's website, on the Velocity layouts with a terracotta accent. The home page leads with a one-line install and a copy button, version and licence badges and two actions, then the project's three jobs, a real configuration file and terminal output, platforms, the latest release, documentation entry points, contributors and sponsors, questions and a closing install line. Documentation pages get a section menu, breadcrumbs, a last-updated line with edit and report links, and previous/next links. Light and dark tokens are gated at WCAG AAA. The sample project is a fictional command-line tool called Open Source (`opensource`); its contributors and sponsors are labelled as fictional on the page.

- **Demo:** <https://themes.static-site-generator.com/opensource/>
- **Licence:** MIT, sample content included (Velocity, from this repository, is MIT too)
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. Its layouts are the ones a live site builds from; the site keeps its own brand in its own front matter and content, never in the theme.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, Open Graph image, feeds, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the brand, five links, search slot, mode control, a source-code icon and an Install action; footer with Product, Docs, Community and Governance columns, the copyright line and the generator credit |
| `_layouts/index.html`, `page.html`, `contact.html`, `404.html` | The four page layouts; `page.html` adds the documentation menu and pager when a page sets `docs_nav` |
| `_layouts/styles.css`, `skeletonic.min.css` | Velocity's tokens and components with the terracotta accent; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Runtime: menu, mode control and the Copy buttons (hidden without JavaScript) |

`content/` holds sixteen English sample pages and a 404. The theme is single-locale.

## Branding a site with front matter

The layouts hold no site name, logo, URL or copyright holder. The template engine sees only a page's own front matter, so a site sets these keys on every page:

| Key | Used for |
| --- | --- |
| `brand_mark`, `brand_name` | The header mark and wordmark; `brand_name` also names the WebSite JSON-LD node and the feed links |
| `nav_extra_label`, `nav_extra_url` | One extra link in the header and the footer's docs column |
| `og_image`, `og_image_width`, `og_image_height` | The default Open Graph and Twitter card |
| `favicon_url`, `touch_icon_url` | Optional: an SVG favicon and an Apple touch icon |
| `form_origin` | The extra origin the CSP `form-action` allows |
| `app_id`, `app_name`, `app_alternate_name` (optional), `app_description`, `app_os`, `app_language`, `app_license` | The SoftwareApplication JSON-LD node; `app_license` is raw JSON (a quoted URL or an array of them) |
| `repo_url`, `repo_label`, `package_url`, `package_label`, `api_url` | Source, package and API reference links, in the footer, the home page and JSON-LD |
| `author_name`, `author_url`, `author_same_as` | The Person JSON-LD node |
| `migration_label` | The footer link to `migration/` |
| `foot_feature_1_anchor` to `foot_feature_6_anchor`, `foot_feature_1_label` to `foot_feature_6_label` | The earlier footer's six links into `features/` (only without `licence_href`) |
| `copyright_year`, `copyright_url`, `copyright_holder`, `licence_note` | The footer's legal line |

The contact page also sets `form_action`, the URL the form posts to. Without `install_command`, the home page renders the earlier product layout, which reads `hero_code_caption`, `hero_code`, `numbers_title`, `numbers_lead`, `metric_1_value` to `metric_4_title`, `features_eyebrow`, `features_title`, `features_lead`, `feature_1_title` to `feature_6_link` (each with `_title`, `_text`, `_href`, `_link`), `commands_eyebrow`, `commands_title`, `commands_lead`, `command_1_badge` to `command_3_link` (each with `_badge`, `_title`, `_text`, `_href`, `_link`), `trust_eyebrow`, `trust_title`, `trust_lead`, `trust_text` and `trust_1_value` to `trust_4_title`. The `_href` values are paths relative to the site root, such as `features/#plugins`.

## Open-source layout keys

Each part of the open-source layout is switched on by a key, and a site
that does not set it keeps the earlier markup unchanged:

| Key | Switches on |
| --- | --- |
| `nav_install_label`, `nav_install_href`, `nav_repo_label` | The five-link header with the source-code icon and the Install action. `nav_community` and `nav_extra_current` mark the current page |
| `licence_href` | The Product, Docs, Community and Governance footer |
| `install_command` | The open-source home page. It also reads `release_version`, `release_date`, `release_date_label`, `licence_name`, `hero_badge_3_key` to `hero_badge_4_value`, `install_caption`, `install_more_label`, `install_more_href`, `repo_cta_label`, `demo_command`, `demo_output`, `demo_caption`, `jobs_title`, `jobs_lead`, `job_1_verb` to `job_3_link` (each with `_verb`, `_title`, `_text`, `_code`, `_href`, `_link`), `example_title`, `example_lead`, `example_file`, `example_code`, `example_run_caption`, `example_run`, `platforms_title`, `platforms_lead`, `platform_1_name` to `platform_3_install`, `platforms_note`, `release_1` to `release_3`, `docs_title`, `docs_lead`, `doc_1_kind` to `doc_4_href`, `community_title`, `community_lead`, `community_1_label` to `community_3_href`, `contributors_title`, `contributor_1` to `contributor_6`, `contributors_note`, `sponsors_title`, `sponsors_lead`, `sponsor_1` to `sponsor_4`, `sponsors_note`, `sponsor_label`, `sponsor_href`, `closing_title` and `closing_lead`; the page body is the questions band, written as the shared FAQ section (`section.faq` with `details.faq-item`) |
| `docs_nav` | The documentation layout on a `page` page; with `pager`, `prev_href`, `prev_label`, `next_href`, `next_label`, `edit_url` and `issue_url` |
| `crumb_label` (with optional `crumb_section_label`, `crumb_section_href`) | Visible breadcrumbs and a BreadcrumbList JSON-LD node |
| `app_price_currency` | An `offers` node with price 0 on the SoftwareApplication JSON-LD |

## Images

The default social card is a stock image on cloudcdn.pro; the page CSP's `img-src` names that host. The theme ships no logo or favicon of its own.

## Known limits

- **Root-only.** Links in content are root-absolute. The gallery build re-bases them onto `/opensource/` (`scripts/rebase_links.py`).
- **English only.**
- **Sample form.** The contact form posts to an example.com address; a site sets `form_action` and `form_origin` to its own endpoint.
