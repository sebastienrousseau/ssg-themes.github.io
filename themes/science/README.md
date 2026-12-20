# Science

A site-tier theme for a scientific or numerical software library. The home page opens on a captioned figure (an inline SVG plot) beside the install command, then numbered sections for a notebook-style first run, the methods set in MathML, a benchmark table that carries its method, reproducibility facts, worked examples and a BibTeX block to copy. Content pages, a contact form and a 404 share one layout with a translucent masthead on paper and ink tokens gated at WCAG AAA. The sample content describes a fictional random-sampling library, Science, from a fictional publisher, Example Co; crate names and URLs use the placeholder `your-library`, and every benchmark, citation and paper on the demo is labelled as sample data.

- **Demo:** <https://themes.static-site-generator.com/science/>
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

`content/` holds twenty sample pages in English, each with a French translation, including `methods/` (MathML equations), `examples/` and `cite/`. The documentation guide lives at `/documentation/`.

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

### Research navigation and home sections

Set `nav_science: "true"` on every page to switch the header to five links (Docs, Methods, Examples, Benchmarks, Cite), a source-code icon (`repo_url`, `repo_label`) and a Get started button carrying `version_label`, and to replace the footer's Features column with a Research column. The site then needs the pages `methods/`, `examples/`, `benchmarks/` and `cite/`; `nav_methods`, `nav_examples`, `nav_benchmarks` and `nav_cite` mark the current one. Without `nav_science` the header and footer print exactly as before.

The home page prints each section below only when its first key is set, and prints the original sections (`platform_1`, `features_heading`, `highlights_heading`, `install_heading`, `trust_heading`, `scale_heading`) only when theirs are set, so a site can use either set or both.

| Section | Keys |
| --- | --- |
| Hero figure (replaces the original hero when set) | `plot_svg` (inline SVG; give it `role="img"` and `aria-labelledby="fig-hero-cap"`), `plot_caption`, `version_label`, `hero_more_href`, `install_label`, `install_tab_1_*` to `install_tab_3_*` (`_label`, `_cmd`) |
| First run | `cell_eyebrow`, `cell_heading`, `cell_lead`, `cell_file`, `cell_in_label`, `cell_out_label`, `cell_code_html` (pre-highlighted, `syn-*` spans), `cell_output` |
| Methods | `methods_eyebrow`, `methods_heading`, `methods_lead`, `method_1_*` to `method_6_*` (`_title`, `_text`, `_anchor` on `methods/`, `_math` as MathML) |
| Benchmarks | `bench_eyebrow`, `bench_heading`, `bench_lead`, `bench_sample_label`, `bench_caption`, `bench_col_name`, `bench_col_value`, `bench_1_*` to `bench_5_*` (`_name`, `_value`, `_bar` from 0 to 100), `bench_method_1_*` to `bench_method_4_*` (`_label`, `_value`), `bench_link` |
| Reproducibility | `repro_eyebrow`, `repro_heading`, `repro_lead`, `repro_1_*` to `repro_6_*` (`_label`, `_value`) |
| Examples | `examples_eyebrow`, `examples_heading`, `examples_lead`, `example_1_*` to `example_3_*` (`_title`, `_text`, `_anchor` on `examples/`) |
| Cite | `cite_eyebrow`, `cite_heading`, `cite_lead`, `cite_file`, `cite_bibtex`, `papers_heading`, `papers_tag`, `paper_1` to `paper_3` |

Front matter that holds `{`, `}` or `=` (BibTeX, code) must write them as `\u007b`, `\u007d` and `\u003d`: the generator reads a block containing a raw brace as TOML.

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
| `label_and` | and |
| `label_api_guide` | API guide |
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
| `label_migrate` | Migrate |
| `label_migration` | Migration |
| `label_nav` | Primary |
| `label_performance` | Performance |
| `label_platforms` | Platforms and targets |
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
| `label_what_it_does` | What it does |
| `label_research` | Research |
| `label_methods` | Methods |
| `label_examples` | Examples |
| `label_benchmarks` | Benchmarks |
| `label_cite` | Cite |
| `label_copy` | Copy |
| `label_copied` | Copied |

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/science/` (`scripts/rebase_links.py`).
- **Generator-injected English.** The search panel the generator adds (its button, placeholder and key hints) and the label it gives scrollable tables are English on every page; the theme cannot translate them.
