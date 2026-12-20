# Digest

A site-tier theme for a hashing library: a product home page with fact cards, a feature bento grid, an install snippet and a security summary; documentation-style content pages; a contact form and a 404. One base layout with a sticky top bar, on light and dark tokens gated at WCAG AAA. The design is derived from the suite's Cipher theme.

- **Demo:** <https://themes.static-site-generator.com/digest/>
- **Licence:** MIT (Cipher's licence is in `LICENSES/`)
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site can build from these layouts unchanged and set its own brand in front matter.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the wordmark, optional logo and badge, search and mode control; footer with feature, docs, project and site links |
| `_layouts/index.html` | Home page: hero, fact cards, feature grid, install snippet, security and "in numbers" sections |
| `_layouts/page.html`, `contact.html`, `404.html` | Content page, contact form page and 404 |
| `_layouts/styles.css`, `skeletonic.min.css` | Cipher's tokens and components; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Navigation, mode toggle, search and FAQ |

`content/` holds seventeen English sample pages for Digest, a fictional password hashing library that shares the theme's name. Its package, crate and command names use the placeholder `your-library`, so no sample snippet points at a real registry package. `assets/_root/` holds a sample `.well-known/security.txt`.

## Branding a site

The layouts see only each page's own front matter, so site-wide keys are set on every page.

Every page:

| Key | Used for |
| --- | --- |
| `name` | Wordmark, feed titles, JSON-LD names, logo alt text |
| `logo_url` | Optional. Logo image in header and footer, and the favicon; without it a text wordmark is shown |
| `brand_badge` | Optional. Small badge after the wordmark, such as a version |
| `cta_label` | Header call to action (links to getting started) |
| `footer_note` | Tagline under the footer wordmark |
| `foot_feature_1_anchor` ... `foot_feature_6_anchor`, `foot_feature_1_label` ... `foot_feature_6_label` | Footer links into sections of the features page |
| `api_docs_url`, `api_docs_label` | API reference link |
| `registry_url`, `registry_label` | Package registry link |
| `repo_url`, `repo_label` | Source repository link |
| `copyright_year`, `copyright_url`, `copyright_holder`, `licence_note` | Footer fine print |
| `footer_made_in` | Optional. Sentence before the generator credit |
| `form_origin` | Origin added to the CSP `form-action` |
| `software_id`, `software_description`, `software_os`, `software_language`, `software_license` | SoftwareApplication JSON-LD (`software_license` is raw JSON: a quoted URL or an array) |
| `author_name`, `author_url`, `author_same_as` | Person JSON-LD |

Pages using `contact`: `form_action`, the URL the form posts to.

Pages using `index`: `hero_fact_1..4_term/value`, `features_title`, `features_lead`, `card_1..6_title/text/anchor/link` (plus `card_1_spec_1..3`, `card_1_anchor_2`, `card_1_link_2`), `install_title`, `install_lead` (HTML), `install_file`, `install_code` (escaped HTML), `trust_title`, `trust_lead`, `trust_text`, `trust_fact_1..4_term/value`, `scale_title`, `scale_lead`, `scale_fact_1..4_term/value`, `scale_list_label`, `scale_item_1..5`.

Navigation highlighting: `nav_features`, `nav_docs`, `nav_migration`, `nav_security`, `nav_faqs`.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/digest/` (`scripts/rebase_links.py`).
- **English only.** No translations ship.
- **Sample form.** The contact form posts to an example.com URL; set `form_action` and `form_origin` to a real endpoint.
