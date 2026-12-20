# Entropy

A site-tier theme for an open-source random-number library: one base layout with a sticky top bar and mega-panel menus, a hero home page, documentation-style content pages, a contact form and a 404, on light and dark tokens gated at WCAG AAA. The sample content describes a fictional random-number library, also named Entropy, from a fictional publisher, Example Co; crate names and URLs use the placeholder `your-library`.

- **Demo:** <https://themes.static-site-generator.com/entropy/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. Live sites build from these layouts and keep their `_layouts/` identical to this directory; each site keeps its own brand in its own config and front matter.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the menu toggle and the Features and Docs panels; footer columns and credits |
| `_layouts/index.html`, `page.html`, `contact.html`, `404.html` | The four page layouts |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Menu disclosure and the light, dark and system theme control |

`content/` holds seventeen sample pages in English, each with a French translation. The documentation guide lives at `/documentation/`.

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
| `nav_start_desc`, `nav_guide_desc`, `nav_migration_desc`, `nav_performance_desc` | Docs menu panel descriptions | |
| `footer_feature_1_*` to `footer_feature_6_*` | Footer features column | `_anchor`, `_label` each |

Pages with `layout: contact` also set `form_action`, the URL the form posts to.

The home page (`layout: index`) sets its own copy: `stage_1_*` to `stage_3_*` (the three decorative hero cards; `stage_2_note` is optional), `platform_1` to `platform_5`, `features_heading`, `feature_1_*` to `feature_6_*` (`_title`, `_text`, `_anchor`, `_link`), `highlights_id`, `highlights_eyebrow`, `highlights_heading`, `highlights_lead`, `highlight_1_*` to `highlight_3_*` (`_tag`, `_title`, `_text`, `_href`, `_link`), `install_heading`, `install_lead`, `install_label`, `install_1`, `install_2`, `code_html` (pre-highlighted HTML with `syn-*` spans), `trust_heading`, `trust_lead`, `trust_text`, `trust_cta`, `metric_1_*` to `metric_4_*` and `stat_1_*` to `stat_4_*` (`_label`, `_value`), `scale_heading`, `scale_lead`, `stream_label` and `stream_1` to `stream_12` (unset ones are skipped).

Every value is printed unescaped, so write `&amp;` and `&lt;` where HTML needs them. The template engine sees only the page's own front matter, so the site-wide keys go in every page; a key left out prints as nothing, and the keys marked required are enforced by `content/content.schema.toml`.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/entropy/` (`scripts/rebase_links.py`).
- **English chrome.** Structural labels in the header and footer (Features, Docs, Contact), the skip link and the contact form labels are English in both locales; the product copy keys are set per locale. The search panel the generator injects is English too.
