# Font

A typeface specimen site. One base layout with a sticky top bar, a specimen page (a navy hero, then one row per weight and style of the family) that serves both left-to-right and right-to-left scripts, a prose page and a 404, on blue light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/font/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.50+ (built and gated with 0.0.77)
- **Category:** Marketing

The layouts are anonymous: they print no site, typeface or person. Every brand string comes from front matter, so a site keeps its name, logo, links, typeface facts, font stylesheets and copyright holder in its own content, and its `_layouts/` stay byte-identical to this theme's.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: `lang` and `dir` from front matter, head, CSP (fonts same-origin, images from `img_origin`), JSON-LD (`WebSite`, `CreativeWork` for the typeface, the author, `WebPage`), up to three font stylesheets, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html` | Top bar: brand, menu toggle, up to four links (each with its own `lang` and `dir` when it names a page in another script), the search slot, and the System / Light / Dark mode control |
| `_layouts/footer.html` | Up to three link columns of three links, the copyright line and the SSG and Skeletonic credit |
| `_layouts/index.html` | The specimen: hero with download and other-script calls to action, one row per weight and style (the Semibold rows behind `has_semibold`), then the page body |
| `_layouts/page.html`, `404.html` | A prose page and the 404 |
| `_layouts/styles.css`, `skeletonic.min.css` | Gallery token vocabulary (`--bg`, `--surface`, `--ink`, `--accent`, `--line`, ...) in light, dark and a Display P3 block, then components and the `.specimen` rows; Skeletonic CSS |
| `_layouts/theme-init.js`, `main.js` | Mode restore before first paint; mode control, navigation drawer and search slot |

## The typeface on show

Headings, labels and navigation use the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere), like every gallery theme. Only the specimen sample lines read `var(--font-specimen)`. A site names its family in one of its own stylesheets and links it from front matter, next to the stylesheets that hold its `@font-face` rules:

```css
:root { --font-specimen: "Your Typeface", "Your Typeface Hebrew"; }
```

List a script extension after the main family and a page in that script falls through to it for each character the main family lacks. The theme ships no font files: unset, the specimen renders in the system stack, as the gallery demo does.

## Front matter

Each page carries the site's brand keys. Leave a key empty and its element is left out.

| Keys | Used for |
| --- | --- |
| `name`, `brand_lead`, `brand_tail`, `logo`, `logo_type`, `banner`, `banner_local`, `img_origin` | Site name in the head and feeds; the brand word (the tail is in the accent colour); icon and header logo; Open Graph image as an absolute URL, or as a path on the site; the extra image host the CSP allows |
| `font_css_1` ... `font_css_3` | Site stylesheets for the typeface: `@font-face` rules and `--font-specimen` |
| `typeface_name`, `typeface_description`, `typeface_designer`, `typeface_designer_2` | The `CreativeWork` node |
| `org_type`, `org_name`, `org_url`, `org_same_as`, `copyright_years` | The author node and the copyright line |
| `nav_1_label` ... `nav_4_label`, `nav_N_url`, `nav_N_lang`, `nav_N_dir`, `nav_N_current` | Header links |
| `foot_a_title`, `foot_a_1_label` ... `foot_a_3_url` (and `foot_b_*`, `foot_c_*`), `foot_X_N_lang`, `foot_X_N_dir`, `foot_licence` | Footer link columns and copy |
| `label_made_with`, `slug_made_with` | Footer credit link text and path; default to "Made with Static Site Generator" and `made-with-static-site-generator/` |
| `language`, `dir`, `label_*` | Page language and direction, and every label the chrome prints, including the style names (`label_w200` ... `label_w900i`) and the generator search labels (`label_search`, `label_search_placeholder`, `label_search_close`, `label_search_navigate`, `label_search_open`) |
| `lang_code`, `lang_change`, `label_langs`, `en_current`, `fr_current`, `home_rel`, `translation_key` | The shared English / French selector, the home path of the page's language (`""` or `"fr/"`), and the key pairing a page with its translation |
| `family`, `sample`, `sample_attrs`, `has_semibold`, `styles_title`, `cta_download`, `cta_download_href`, `cta_other`, `cta_other_href`, `cta_other_lang` | The specimen page; `sample_attrs` adds attributes to each sample, such as ` lang="he" dir="rtl"` for a second script |
| `title`, `description`, `eyebrow`, `headline`, `lead`, `cta_home` | Per-page head and heading |

## Sample content

`content/` is a generic typeface, "Font" at example.com, in English and, under `content/fr/`, French: the Latin specimen, a Hebrew specimen (its samples set right to left with `lang="he"`, no Semibold rows), a licence page, the credit page and the 404. The French pages use translated slugs (`hebreu`, `fait-avec-static-site-generator`) and a French pangram as the sample. It has no logo and no font files; its Open Graph image is the theme screenshot (`banner_local`).

## Accessibility

- AAA contrast in light, dark and the system mode, measured from rendered pixels.
- Every target at least 44 by 44 CSS px; the mode control names its state.
- Reflows at 320 px in both directions; specimen samples wrap anywhere rather than scroll.
- `prefers-reduced-motion`, `forced-colors` and print styles.

## Fidelity gate

A site using these layouts checks this repository out at a pinned commit in CI and fails when its `_layouts/` differ from `themes/font/_layouts/`. Change the layouts here first, then run `make theme-sync` in the site and bump its pin.
