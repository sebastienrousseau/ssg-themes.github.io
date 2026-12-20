# Cryptography

A site-tier theme for an open-source cryptography library: one base layout with a sticky top bar and mega-panel menus, a hero home page, documentation-style content pages, a contact form and a 404, on light and dark tokens gated at WCAG AAA. The sample content describes a fictional post-quantum cryptography library, also named Enclave, from a fictional publisher, Example Co; crate names and URLs use the placeholder `your-library`.

- **Demo:** <https://themes.static-site-generator.com/cryptography/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. Live sites build from these layouts and keep their `_layouts/` identical to this directory; each site keeps its own brand in its own config and front matter.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the menu toggle and the Features and Docs panels; footer columns and credits |
| `_layouts/index.html`, `page.html`, `contact.html`, `404.html` | The four core page layouts |
| `_layouts/for-banks.html`, `why.html` | Optional landing pages: a review-evidence page with a verify panel, and a "why this library" story page; set `banks_menu` on every page to add the For banks menu and footer links |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Menu disclosure and the light, dark and system theme control |

`content/` holds seventeen sample pages in English, each with a French translation. The documentation guide lives at `/guide/`.

## Branding a site

The layouts hold no site, product or person names. A site brands them with front-matter keys:

| Key | Where it prints | Notes |
| --- | --- | --- |
| `brand_name` | Wordmark, logo `alt`, feed titles, JSON-LD names | Required |
| `brand_id` | JSON-LD `@id` fragment of the software | Required; URL-safe |
| `logo_url` | Header logo and favicon | Optional; without it the header shows a text wordmark and the favicon is `favicon.ico` |
| `product_description` | JSON-LD `SoftwareApplication.description` | Required |
| `product_os`, `product_language` | JSON-LD `operatingSystem`, `programmingLanguage` | Required |
| `product_license` | JSON-LD `license` | Required; a JSON array of licence URLs, printed as is |
| `product_version` | JSON-LD `softwareVersion` | Optional |
| `repo_url`, `repo_label` | Footer, home page button, JSON-LD `codeRepository` | Optional pair |
| `package_url`, `package_label` | Footer, JSON-LD `downloadUrl` | Optional pair |
| `api_docs_url`, `api_docs_label` | Footer, JSON-LD `softwareHelp` | Optional pair |
| `manual_url`, `manual_label` | Footer | Optional pair |
| `author_type`, `author_name`, `author_url` | JSON-LD publisher (`Person` or `Organization`) | Required |
| `author_same_as` | JSON-LD `sameAs` | Optional; a JSON array, printed as is |
| `copyright_year`, `copyright_holder`, `copyright_url` | Footer copyright line | Optional; the line is skipped without `copyright_holder` |
| `licence_note` | Footer licence sentence | Required |
| `footer_tagline` | Before the footer credit | Optional |
| `form_origin` | CSP `form-action` | Origin the contact form posts to |
| `nav_feature_1_*` to `nav_feature_4_*` | Features menu panel | `_anchor`, `_title`, `_desc` each |
| `nav_security_1_*` to `_4_*`, `nav_benchmarks_1_*` to `_4_*`, `nav_faq_1_*` to `_4_*` | Security, Benchmarks and FAQ menu panels; without them each stays a plain link | `_anchor`, `_title`, `_desc` each |
| `nav_start_desc`, `nav_guide_desc`, `nav_migration_desc`, `nav_performance_desc` | Docs menu panel descriptions | |
| `footer_feature_1_*` to `footer_feature_6_*` | Footer features column | `_anchor`, `_label` each |

Pages with `layout: contact` also set `form_action`, the URL the form posts to.

The home page (`layout: index`) sets its own copy: `eyebrow`, `headline`, `headline_muted`, `lead`, `photo` and `photo_alt` (a cloudcdn-style stem; the layout adds `-wide-768/1280/1920`), `hero_cta_2` and `hero_cta_2_href` (falls back to the features page), `install_1`, `spec_line`, `hero_link` and `hero_link_href`; `hl_heading` and `hl_1_*` to `hl_5_*` (`_value`, `_text`) for the highlights strip; `how_eyebrow`, `how_heading`, `how_heading_muted`, `how_lead`, `how_1_*` to `how_3_*` (`_title`, `_text`, `_code`) and `how_note`; `install_heading`, `install_lead`, `install_label`, `install_2`, `code_html` (pre-highlighted HTML with `syn-*` spans); `demo_gif` with `demo_*` (`_width`, `_height`, `_eyebrow`, `_heading`, `_lead`, `_alt`, `_caption`); `whynow_*` (`_photo`, `_alt`, `_eyebrow`, `_heading`, `_text`, `_1_year` to `_3_year`, `_1_text` to `_3_text`, `_cta`); `highlights_id`, `highlights_eyebrow`, `highlights_heading`, `highlights_lead`, `highlight_1_*` to `highlight_3_*` (`_tag`, `_title`, `_text`, `_href`, `_link`) and an optional `highlight_2_badge`; `features_heading`, `features_heading_muted`, `features_lead`, `feature_1_*` to `feature_6_*` (`_title`, `_text`, `_anchor`, `_link`); `pillars_*` and `pillar_1_*` to `pillar_3_*` (`_photo`, `_alt`, `_title`, `_text`, `_href`, `_link`); `research_*` and `research_1_*` to `research_3_*`; `trust_heading`, `trust_lead`, `trust_text`, `trust_cta` and `metric_1_*` to `metric_4_*` (`_label`, `_value`). The highlights, how-it-works, demo, why-now, pillars and research sections render only when their heading key is set.

Every value is printed unescaped, so write `&amp;` and `&lt;` where HTML needs them. The template engine sees only the page's own front matter, so the site-wide keys go in every page; a key left out prints as nothing, and the keys marked required are enforced by `content/content.schema.toml`.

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
| `label_api_guide` | API guide |
| `label_benchmarks` | Benchmarks |
| `label_benchmarks_menu` | Benchmarks menu |
| `label_breadcrumb` | Breadcrumb |
| `label_built_with` | Built with the |
| `label_changelog` | Changelog |
| `label_code_example` | Example: a shared secret in ten lines of Rust |
| `label_colophon` | Colophon |
| `label_contact` | Contact |
| `label_contributing` | Contributing |
| `label_docs` | Docs |
| `label_docs_menu` | Docs menu |
| `label_faqs` | FAQ |
| `label_faqs_menu` | FAQ menu |
| `label_features` | Features |
| `label_features_menu` | Features menu |
| `label_form_email` | Email |
| `label_form_email_hint` | Used only to reply to you. |
| `label_form_message` | Message |
| `label_form_name` | Your name |
| `label_form_send` | Send message |
| `label_getting_started` | Getting started |
| `label_home` | `{{brand_name}} home` |
| `label_home_crumb` | Home |
| `label_home_page` | Go to the home page |
| `label_in_detail` | `{{brand_name}} in detail` |
| `label_install` | Install |
| `label_menu` | Menu |
| `label_migration` | Migration |
| `label_nav` | Primary navigation |
| `label_performance` | Performance |
| `label_privacy` | Privacy |
| `label_project` | Project |
| `label_read_guide` | Read the getting started guide |
| `label_reduce_motion` | Reduce motion |
| `label_security` | Security |
| `label_security_menu` | Security menu |
| `label_site` | Site |
| `label_sitemap` | Sitemap |
| `label_skip` | Skip to main content |
| `label_start` | Get started |
| `label_terms` | Terms |
| `label_theme` | Colour theme: |
| `label_theme_dark` | Dark |
| `label_theme_light` | Light |
| `label_theme_system` | System |
| `label_what_it_does` | What it does |

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/cryptography/` (`scripts/rebase_links.py`).
- **English bank-reviewer pages.** The `why` and `for-banks` layouts, and the header and footer entries they add when `banks_menu` is set, keep their English copy; the sample site does not use them, so they have no keys yet.
- **Generator-injected English.** The search panel the generator adds (its button, placeholder and key hints) and the label it gives scrollable tables are English on every page; the theme cannot translate them.
