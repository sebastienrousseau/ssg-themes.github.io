# API

A developer site for an HTTP API, in Luminous Blue. It keeps the template contract of the retired Document theme (the same front matter keys, layouts and playground) and builds an API product site on it: a first request in the home banner, in cURL and one SDK with a copy button and the JSON it returns; a quickstart in three steps; a bento of production features; an endpoint list with method badges; errors and rate limits; a release and status band; and documentation pages with a version badge, copyable code blocks, a two-column endpoint reference, page dates and edit links. Light and dark tokens are gated at WCAG AAA.

The palette starts from Luminous Blue, the WGSN x Coloro Colour of the Year 2027 (Coloro 125-28-38). WGSN publishes the Coloro code, not an sRGB value; read as CIE LCh (lightness 28, chroma 38, hue 125 x 2.25 = 281.25 degrees) it is `#13427c`, the light-scheme accent. The dark scheme lifts the same hue to `#93b6ff` so links clear 7:1 on the navy ground.

- **Demo:** <https://themes.static-site-generator.com/api/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.50+ (built and gated with 0.0.77)
- **Category:** Documentation
- **Layout direction:** apple.com widths (1068 px bands, 734 px reading, 1260 px for the reference), display type at 32, 40 and 48 px weight 600, a 20 px bento gap with 28 px tiles, a translucent top bar inside `@supports` over an opaque default, and transform-only scroll reveals that switch off with reduced motion

The layouts are anonymous: they print no site, library or person. Every brand string comes from front matter, so a site keeps its name, links, labels, software facts, images and copyright holder in its own content, and its `_layouts/` stay byte-identical to this theme's.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (`wasm-unsafe-eval` for a playground, images from `img_origin`, forms to `form_origin`), Open Graph, JSON-LD (`TechArticle`, the author, `SoftwareSourceCode`, an optional `SoftwareApplication`, `WebSite`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html` | Top bar: the `logo` image, or the theme's inline beonux mark when `logo` is empty, and the site name, menu toggle, up to five links (`nav_N_cur` marks the current one) and an optional call-to-action pill (`nav_cta_label`, `nav_cta_url`), the language menu (shown when `lang_2_label` is set), the search slot, and the System / Light / Dark mode control |
| `_layouts/footer.html` | The site name and note, up to sixteen documentation links, two optional columns of six (`fc2_*`, `fc3_*`), the copyright line and the SSG and Skeletonic credit |
| `_layouts/index.html` | Home: a navy banner with an optional release pill (`hero_news`) and either artwork on its right half (`hero_img`) or a request console (`req_tab_N`, `req_code_N`, `res_*`) with a copy button; optional quickstart steps (`steps_h`, `sN_*`), code tabs, feature cards with tag chips (`fN_tag`) laid out as a bento, an endpoint list (`ref_h`, `ep_N_*`), a comparison table, three trade-off cards, a release and status band (`rel_*`, `status_*`), and either four facts (`proof_h`) or a closing call to action (`close_h`). Each section is left out when its heading is empty |
| `_layouts/doc.html` | A documentation page: a navy band with the breadcrumbs (an optional parent crumb), eyebrow, title, lead and an optional version badge, then a sidebar of up to twenty links with the current one marked, copy-as-Markdown, the body (with a copy button on each code block when `label_copy_code` is set), the last-updated date with edit and report links (`label_updated`), a pager and up to eight contents links. A body holding `.endpoint` sections gets the wide two-column reference layout |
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
| `img_origin`, `form_origin`, `favicon`, `logo` | The extra image host and form endpoint the CSP allows; icons. With `favicon` empty the page links `/assets/marks/api-favicon.svg` |
| `og_image`, `og_image_width`, `og_image_height`, `og_image_local`, `og_image_alt` | Open Graph image as an absolute URL, or as a path on the site |
| `org_type`, `org_name`, `org_url`, `org_same_as_1`, `org_same_as_2` | The author node and the copyright line |
| `software_name`, `software_description`, `software_language`, `software_platforms`, `software_repo`, `software_licence_url`, `software_version` | The `SoftwareSourceCode` node |
| `app_name`, `app_path`, `app_os` | An optional `SoftwareApplication` node, for a command-line tool |
| `nav_1_label` ... `nav_5_label`, `nav_N_url`, `nav_N_cur`, `nav_cta_label`, `nav_cta_url` | Header links and the call-to-action pill |
| `lang_code`, `lang_change`, `lang_1_label` ... `lang_3_label`, `lang_N_code`, `lang_N_url`, `lang_N_current` | The language menu |
| `side_1_label` ... `side_20_label`, `side_N_url`, `side_N_cur` | The documentation sidebar; `side_N_cur` is ` aria-current="page"` on the page it names |
| `foot_1_label` ... `foot_16_label`, `foot_N_url`, `footer_note`, `fc2_h`, `fc2_N_label`, `fc2_N_url`, `fc3_*` | Footer links, the two optional columns and the note |
| `crumb_ld`, `crumb_home_path`, `crumb_parent_label`, `crumb_parent_url`, `crumb_parent_path` | A `BreadcrumbList` node and an optional parent crumb on documentation pages |
| `doc_badge_label`, `doc_badge`, `label_copy_code`, `label_updated`, `label_edit`, `edit_url`, `label_report`, `report_url` | The version badge, code copy buttons and the page facts row |
| `label_*`, `nav_home`, `llms_url` | Every label the chrome prints, so each locale is labelled in its own language |
| `title`, `description`, `eyebrow`, `headline`, `lead`, `prev_href`, `prev_label`, `next_href`, `next_label`, `toc_1` ... `toc_8`, `toc_N_id` | Per page |
| `hero_*`, `cta_*`, `tab_1` ... `tab_4`, `code_1` ... `code_4`, `f1_h` ... `f4_body`, `matrix_h`, `m_col_0` ... `m_col_5`, `m_row_1` ... `m_row_8`, `m_row_R_C`, `m_row_R_C_s` (`pass` or `fail`), `limits_h`, `l1_h` ... `l3_body`, `proof_h`, `proof_1_t` ... `proof_4_d`, and the optional keys named in the `index.html` row above | The home page |

## Sample content

`content/` documents Smalt, a fictional HTTP API that checks markup documents and returns each fault with its line, column and a stable code, at example.com, in English and French. The pages follow the Diataxis split the top bar names: a quickstart; guides for authentication, errors and rate limits, and the playground; a concepts page; an API reference of five endpoints with parameters, requests and responses; a Keep a Changelog changelog with dated API versions; a sample status page; a licence page, the colophon and the 404. The playground's fault codes are the API's, so a document pasted there gets the code and position the sample responses show. Nothing on the site calls a real service. The sample sets no `logo`, so the header shows the theme's beonux mark (`assets/marks/api-symbolic.svg`, inlined) and the favicon is `assets/marks/api-favicon.svg`; both are byte-identical copies of the CloudCDN masters at `beonux-icons/v1/ssg-themes/`. The Open Graph image is the theme screenshot (`og_image_local`).

## Accessibility

- AAA contrast in light, dark and the system mode, measured from rendered pixels.
- Every target at least 44 by 44 CSS px; the mode control names its state.
- Reflows at 320 px; code blocks wrap rather than scroll on narrow screens.
- `prefers-reduced-motion`, `prefers-reduced-transparency`, `prefers-contrast`, `forced-colors` and print styles.
- The scroll reveals move tiles with `transform` only, never opacity, so every frame is legible.

## Fidelity gate

A site using these layouts checks this repository out at a pinned commit in CI and fails when its `_layouts/` differ from `themes/api/_layouts/`. Change the layouts here first, then run `make theme-sync` in the site and bump its pin.
