# Vault

A site-tier theme on the PRISM design for a self-hosted security service: a product home page, long-form pages for white papers, comparison tables and SDK guides, a contact page and a 404, with a mega-menu top bar, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/vault/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site builds from these layouts and keeps its own brand in its own front matter.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the Developers and For banks panels; footer with the mode control and the credits |
| `_layouts/index.html` | Home page: a hero from front matter, then the page body |
| `_layouts/page.html`, `404.html` | Content pages and the not-found page |
| `_layouts/styles.css`, `main.js`, `theme-init.js` | PRISM's stylesheet and scripts; the `@font-face` URLs are relative to the stylesheet, so the fonts load under a sub-path |
| `_layouts/extensions.css`, `extensions.js` | Additions on top of PRISM: shell extras, content components and the three-state mode control |

The theme has no `skeletonic.min.css`: PRISM is its own design system.

`content/` holds thirty English sample pages for an imaginary product, "Example Vault": the home page, solutions, standards, research, news, about and contact, the SDK index and six SDK pages, five comparison pages and nine white-paper pages. The theme is English only.

`assets/_root/` holds the Inter and JetBrains Mono subsets (SIL Open Font License 1.1) and a sample `security.txt`.

## Branding a site with front matter

The layouts carry no brand. The template engine sees only the page's own front matter, so a site sets these keys on **every** page:

| Key | Used for |
| --- | --- |
| `name` | Web app manifest name |
| `brand_name` | Header wordmark, its `aria-label` ("<name> home") and the RSS link title |
| `version` | "Suite version" in the hero, page meta and footer; the footer links to `/news/#release-<version>` |
| `docs_url` | Header "Docs" link and footer API reference link (both omitted when unset) |
| `repo_url` | Header "View source" button and footer source link (both omitted when unset) |
| `security_policy_url` | Footer "Security policy" link (omitted when unset) |
| `form_origin` | Added to the CSP `form-action` directive after `'self'` |
| `nav_developers_html` | Raw HTML inside the Developers mega-menu panel (headings and `panel-grid` lists) |
| `jsonld_site` | Raw JSON objects (comma-separated, no surrounding brackets) placed before the `WebPage` node in the JSON-LD `@graph` |
| `org_id` | `isPartOf` of the `WebPage` node (omitted when unset) |
| `footer_packages_label`, `footer_sdks_label`, `footer_docs_label`, `footer_source_label` | Footer link labels |
| `licence_note` | Footer licence line (omitted when unset) |
| `copyright_holder`, `copyright_url`, `copyright_years` | Optional "© years holder." prefix of the licence line |
| `footer_independence` | Footer disclaimer paragraph (omitted when unset) |
| `footer_made_in` | Optional sentence before the "Built with" credit |

Per page: `title`, `description`, `eyebrow`, `headline`, `lead`, `date`, `author`, `language`, `layout`; the home page adds `spec_line`, and the 404 page `nf_cta`.

Write `jsonld_site` as a YAML double-quoted string with braces escaped as `{` and `}`: the front-matter reader treats a block holding both `{` and `=` (the panel HTML) as TOML.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/vault/` (`scripts/rebase_links.py`).
- **English only.** There is no French locale.
- **Raw values.** `nav_developers_html` and `jsonld_site` are output unescaped; they are trusted site configuration, not user input.
