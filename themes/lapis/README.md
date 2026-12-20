# Lapis

A documentation site for a library with a playground, in Luminous Blue. It keeps the template contract of the retired Document theme (the same front matter keys, layouts and playground) and gives it a different face: a top bar with centred links and a call-to-action pill, a navy home banner with wave artwork beside the copy, code tabs drawn as a terminal window, feature cards and large facts, and a navy page band over every prose and documentation page. Light and dark tokens are gated at WCAG AAA.

The palette starts from Luminous Blue, the WGSN x Coloro Colour of the Year 2027 (Coloro 125-28-38). WGSN publishes the Coloro code, not an sRGB value; read as CIE LCh (lightness 28, chroma 38, hue 125 x 2.25 = 281.25 degrees) it is `#13427c`, the light-scheme accent. The dark scheme lifts the same hue to `#93b6ff` so links clear 7:1 on the navy ground.

- **Demo:** <https://themes.static-site-generator.com/lapis/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.50+ (built and gated with 0.0.77)
- **Category:** Documentation

The layouts are anonymous: they print no site, library or person. Every brand string comes from front matter, so a site keeps its name, links, labels, software facts, images and copyright holder in its own content, and its `_layouts/` stay byte-identical to this theme's.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (`wasm-unsafe-eval` for a playground, images from `img_origin`, forms to `form_origin`), Open Graph, JSON-LD (`TechArticle`, the author, `SoftwareSourceCode`, an optional `SoftwareApplication`, `WebSite`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html` | Top bar: the `logo` image and site name, menu toggle, up to four links and an optional call-to-action pill (`nav_cta_label`, `nav_cta_url`), the language menu (shown when `lang_2_label` is set), the search slot, and the System / Light / Dark mode control |
| `_layouts/footer.html` | The site name and note, up to sixteen documentation links, the copyright line and the SSG and Skeletonic credit |
| `_layouts/index.html` | Home: a navy banner with optional artwork on its right half (`hero_img`, shown from 64rem up), up to four code tabs in a terminal window, up to four code tabs, four feature cards, a comparison table of up to five columns and eight rows, three trade-off cards, four facts and a closing call to action. Each section is left out when its heading is empty |
| `_layouts/doc.html` | A documentation page: a navy band with the breadcrumbs, eyebrow, title and lead, then a sidebar of up to twenty links with the current one marked, copy-as-Markdown, the body, a pager and up to four contents links |
| `_layouts/page.html`, `404.html` | A prose page and the 404, each under a navy band |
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
| `nav_1_label` ... `nav_4_label`, `nav_N_url`, `nav_cta_label`, `nav_cta_url` | Header links and the call-to-action pill |
| `lang_code`, `lang_change`, `lang_1_label` ... `lang_3_label`, `lang_N_code`, `lang_N_url`, `lang_N_current` | The language menu |
| `side_1_label` ... `side_20_label`, `side_N_url`, `side_N_cur` | The documentation sidebar; `side_N_cur` is ` aria-current="page"` on the page it names |
| `foot_1_label` ... `foot_16_label`, `foot_N_url`, `footer_note` | Footer links and note |
| `label_*`, `nav_home`, `llms_url` | Every label the chrome prints, so each locale is labelled in its own language |
| `title`, `description`, `eyebrow`, `headline`, `lead`, `prev_href`, `prev_label`, `next_href`, `next_label`, `toc_1` ... `toc_4`, `toc_N_id` | Per page |
| `hero_*`, `cta_*`, `tab_1` ... `tab_4`, `code_1` ... `code_4`, `f1_h` ... `f4_body`, `matrix_h`, `m_col_0` ... `m_col_5`, `m_row_1` ... `m_row_8`, `m_row_R_C`, `m_row_R_C_s` (`pass` or `fail`), `limits_h`, `l1_h` ... `l3_body`, `proof_h`, `proof_1_t` ... `proof_4_d` | The home page |

## Sample content

`content/` documents Lapis as a fictional library that checks markup documents and reports each fault with its line and column, at example.com, in English and French: the home page, a getting-started page, a formats page, the playground, a licence page and the 404. Its logo (`assets/logo.svg`) and banner artwork (`assets/hero.svg`) are plain SVGs drawn for the sample; its Open Graph image is the theme screenshot (`og_image_local`).

## Accessibility

- AAA contrast in light, dark and the system mode, measured from rendered pixels.
- Every target at least 44 by 44 CSS px; the mode control names its state.
- Reflows at 320 px; code blocks wrap rather than scroll on narrow screens.
- `prefers-reduced-motion`, `prefers-contrast`, `forced-colors` and print styles.

## Fidelity gate

A site using these layouts checks this repository out at a pinned commit in CI and fails when its `_layouts/` differ from `themes/lapis/_layouts/`. Change the layouts here first, then run `make theme-sync` in the site and bump its pin.
