# Scaffold

A documentation site for a CSS framework published in many languages. One base layout with a glass top bar, centred page headings over one raised content card, a contact form, a thank-you page, an offline page and a 404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/scaffold/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.50+ (built and gated with 0.0.77)
- **Category:** Documentation

The layouts are anonymous: they print no site, product or person. Every brand string and interface label comes from front matter, so a site keeps its name, logo, links and copyright holder in its own content, can translate every label, and its `_layouts/` stay byte-identical to this theme's.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, Open Graph, icons, JSON-LD (`SoftwareSourceCode`, `WebSite`, `WebPage`), `{{> header}}`, main region, `{{> footer}}`, scripts; `meta_robots` and `hreflang` blocks a layout can override |
| `_layouts/header.html` | Glass top bar: brand, menu toggle, up to five links and a call to action, the search slot, and the System / Light / Dark mode control |
| `_layouts/footer.html` | Back-to-top link; brand and tagline; up to four link columns of five links; copyright line; the SSG and Skeletonic credit |
| `_layouts/index.html`, `page.html` | Eyebrow, headline and lead centred over one content card holding the page body |
| `_layouts/contact.html` | The same, then a contact form card built from front matter |
| `_layouts/thanks.html`, `offline.html`, `404.html` | The same, marked `noindex`; `404.html` also empties `hreflang` |
| `_layouts/styles.css`, `skeletonic.min.css` | Gallery token vocabulary (`--bg`, `--surface`, `--ink`, `--accent`, `--line`, ...) in light, dark and a Display P3 block, then components; Skeletonic CSS 3.0.0 core |
| `_layouts/theme-init.js`, `main.js` | Mode restore before first paint; mode control, navigation drawer, search slot and named scroll regions |

## Front matter

Each page carries the site's brand keys as flat keys. Leave a key empty and its element is left out.

| Keys | Used for |
| --- | --- |
| `name`, `logo`, `icon_png`, `icon_apple`, `theme_color`, `locale`, `banner` | Brand in the header and footer, icons, `og:site_name`, `og:locale`, `og:image` |
| `language`, `text_dir` | `<html lang>` and, for right-to-left scripts, `dir="rtl"` |
| `img_origin`, `form_origin` | Extra origins the CSP allows for images and for the contact form (`connect-src`, `form-action`) |
| `extra_css`, `extra_css_2` | Same-origin stylesheets loaded before and after `styles.css` |
| `home_url` | Where the brand links, for example a locale's home page; defaults to `{{site_path}}` |
| `nav_1_label` ... `nav_5_label`, `nav_N_url`, `nav_cta_label`, `nav_cta_url` | Header links and the call to action |
| `foot_a_title`, `foot_a_1_label` ... `foot_a_5_url` (and `foot_b_*`, `foot_c_*`, `foot_d_*`) | Footer link columns |
| `form_action`, `form_heading`, `form_intro`, `form_name_label`, `form_email_label`, `form_subject_label`, `form_message_label`, `form_submit_label` | The contact layout's form, printed below the page body when `form_action` is set; the subject field only when it has a label |
| `label_skip`, `label_menu`, `label_nav`, `label_mode`, `label_top` | Translated interface labels; English when empty |
| `tagline`, `org_type`, `org_name`, `org_url`, `copyright_year`, `licence_note` | Footer copy and the JSON-LD author |
| `software_name`, `software_language`, `software_runtime`, `software_repo`, `software_version`, `software_licence` | The `SoftwareSourceCode` node |
| `title`, `description`, `eyebrow`, `headline`, `lead` | Per-page head and heading; `headline` falls back to `title` |

## Sample content

`content/` is a sample CSS framework, "Scaffold" at example.com, with placeholder package names such as `your-framework`, in English and French: home, getting started, components, contact, thanks, offline and 404. The sample loads no images and has no logo.

## Accessibility

- AAA contrast in light, dark and the system mode, measured from rendered pixels.
- Every target at least 44 by 44 CSS px; the mode control names its state ("Colour theme: Dark").
- Reflows at 320 px: code blocks and tables wrap rather than scroll.
- `prefers-reduced-motion`, `forced-colors` and print styles.

## Fidelity gate

A site using these layouts checks this repository out at a pinned commit in CI and fails when its `_layouts/` differ from `themes/scaffold/_layouts/`. Change the layouts here first, then run `make theme-sync` in the site and bump its pin.
