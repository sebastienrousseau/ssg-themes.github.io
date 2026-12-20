# Document

A documentation site for a document-format library with a playground. One base layout with a sticky top bar and a language menu, a home page (hero, code tabs, feature cards, a comparison table, trade-offs and measured facts), documentation pages with a sidebar, breadcrumbs, contents, a copy-as-Markdown button and a pager, a prose page and a 404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/document/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.50+ (built and gated with 0.0.77)
- **Category:** Documentation

The layouts are anonymous: they print no site, library or person. Every brand string comes from front matter, so a site keeps its name, links, labels, software facts, images and copyright holder in its own content, and its `_layouts/` stay byte-identical to this theme's.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (`wasm-unsafe-eval` for a playground, images from `img_origin`, forms to `form_origin`), Open Graph, JSON-LD (`TechArticle`, the author, `SoftwareSourceCode`, an optional `SoftwareApplication`, `WebSite`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html` | Top bar: brand, menu toggle, up to four links, the language menu (shown when `lang_2_label` is set), the search slot, and the System / Light / Dark mode control |
| `_layouts/footer.html` | The site name and note, up to sixteen documentation links, the copyright line and the SSG and Skeletonic credit |
| `_layouts/index.html` | Home: hero with an optional image, up to four code tabs, four feature cards, a comparison table of up to five columns and eight rows, three trade-off cards, four facts and a closing call to action. Each section is left out when its heading is empty |
| `_layouts/doc.html` | A documentation page: sidebar of up to twenty links with the current one marked, breadcrumbs, copy-as-Markdown, the body, a pager and up to four contents links |
| `_layouts/page.html`, `404.html` | A prose page and the 404 |
| `_layouts/styles.css`, `skeletonic.min.css` | Gallery token vocabulary (`--bg`, `--surface`, `--ink`, `--accent`, `--line`, ...) in light, dark and a Display P3 block, then the components, including the playground's; Skeletonic CSS |
| `_layouts/theme-init.js`, `main.js` | Mode restore before first paint; mode control, navigation drawer, search slot, code tabs and copy-as-Markdown |

## The playground

The playground is content, not layout: its markup sits in the page body with a `<script type="module">` that only that page loads, so its engine never weighs on the rest of the site. The styles (`.playground-box`, `.demo-step`, `.pill`, `.stat-pill`, `.output-view` and friends) are in `styles.css`. The sample's `assets/playground.js` checks that the document is well-formed with a small scanner that reads it as a string and writes results as text, so input never becomes markup; a site points the same markup at its own engine, such as a WebAssembly build, which the CSP allows to compile.

## Front matter

ssg gives a layout no site-wide variables and no nested front matter, so each page carries the site's brand keys as flat keys. Keep them in one file per locale and copy them into every page with a script; leave a key empty and its element is left out.

| Keys | Used for |
| --- | --- |
| `name`, `short_name`, `author`, `base_path`, `locale_path`, `copyright_year` | Site name, the root and the current locale's root |
| `img_origin`, `form_origin`, `favicon`, `logo` | The extra image host and form endpoint the CSP allows; icons |
| `og_image`, `og_image_width`, `og_image_height`, `og_image_local`, `og_image_alt` | Open Graph image as an absolute URL, or as a path on the site |
| `org_type`, `org_name`, `org_url`, `org_same_as_1`, `org_same_as_2` | The author node and the copyright line |
| `software_name`, `software_description`, `software_language`, `software_platforms`, `software_repo`, `software_licence_url`, `software_version` | The `SoftwareSourceCode` node |
| `app_name`, `app_path`, `app_os` | An optional `SoftwareApplication` node, for a command-line tool |
| `nav_1_label` ... `nav_4_label`, `nav_N_url` | Header links |
| `lang_code`, `lang_change`, `lang_1_label` ... `lang_3_label`, `lang_N_code`, `lang_N_url`, `lang_N_current` | The language menu |
| `side_1_label` ... `side_20_label`, `side_N_url`, `side_N_cur` | The documentation sidebar; `side_N_cur` is ` aria-current="page"` on the page it names |
| `foot_1_label` ... `foot_16_label`, `foot_N_url`, `footer_note` | Footer links and note |
| `label_*`, `nav_home`, `llms_url` | Every label the chrome prints, so each locale is labelled in its own language |
| `title`, `description`, `eyebrow`, `headline`, `lead`, `prev_href`, `prev_label`, `next_href`, `next_label`, `toc_1` ... `toc_4`, `toc_N_id` | Per page |
| `hero_*`, `cta_*`, `tab_1` ... `tab_4`, `code_1` ... `code_4`, `f1_h` ... `f4_body`, `matrix_h`, `m_col_0` ... `m_col_5`, `m_row_1` ... `m_row_8`, `m_row_R_C`, `m_row_R_C_s` (`pass` or `fail`), `limits_h`, `l1_h` ... `l3_body`, `proof_h`, `proof_1_t` ... `proof_4_d` | The home page |

## Sample content

`content/` documents Document, a fictional library that edits structured documents and writes them back with their formatting kept, at example.com, in English and French: the home page, a getting-started page, a formats page, the playground, a licence page and the 404. It has no logo; its Open Graph image is the theme screenshot (`og_image_local`).

## Accessibility

- AAA contrast in light, dark and the system mode, measured from rendered pixels.
- Every target at least 44 by 44 CSS px; the mode control names its state.
- Reflows at 320 px; code blocks wrap rather than scroll on narrow screens.
- `prefers-reduced-motion`, `prefers-contrast`, `forced-colors` and print styles.

## Fidelity gate

A site using these layouts checks this repository out at a pinned commit in CI and fails when its `_layouts/` differ from `themes/document/_layouts/`. Change the layouts here first, then run `make theme-sync` in the site and bump its pin.
