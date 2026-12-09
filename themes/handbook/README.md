# Handbook

A single-page setup guide. One base layout with a header (section links, the search slot and a System / Light / Dark mode control), a guide page (a soft hero with two calls to action and an optional picture, then the whole guide in one reading column), a prose page for an appendix and a 404, on blue light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/handbook/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.50+ (built and gated with 0.0.77)
- **Category:** Documentation

The layouts are anonymous: they print no site, product or person. Every brand string comes from front matter, so a site keeps its name, links, images, software facts and copyright holder in its own content, and its `_layouts/` stay byte-identical to this theme's.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: `lang` from front matter, head, CSP (same-origin, plus the one image host in `img_origin`), Open Graph image, JSON-LD (`WebSite`, the author, `SoftwareSourceCode` for what the guide sets up, `WebPage`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html` | Brand word (the tail in the accent colour), up to four links, the search slot and the mode control |
| `_layouts/footer.html` | Up to three footer links, the copyright line with an optional contributors link, and the SSG credit |
| `_layouts/index.html` | The guide: hero with eyebrow, heading, lead, two calls to action and an optional picture, then the page body in one column |
| `_layouts/page.html`, `404.html` | A prose page and the 404 |
| `_layouts/styles.css` | Gallery token vocabulary (`--bg`, `--surface`, `--ink`, `--accent`, `--line`, ...) in light, dark and a Display P3 block, then the header, hero, guide and footer |
| `_layouts/theme-init.js`, `main.js` | Mode restore before first paint; the three-state mode control and the search slot |

## Front matter

ssg gives a layout no site-wide variables, so each page carries the site's brand keys. Keep them in one file and copy them into every page with a script (see the sample site's `scripts/brand_keys.py` pattern). Leave a key empty and its element is left out.

| Keys | Used for |
| --- | --- |
| `name`, `brand_lead`, `brand_tail`, `label_home`, `logo`, `logo_type` | Site name in the head; the brand word and its accent tail; the home link's name; an optional icon |
| `banner`, `banner_width`, `banner_height`, `banner_local`, `banner_alt`, `img_origin` | Open Graph image as an absolute URL with its size, or a path on the site; the extra image host the CSP allows |
| `org_type`, `org_name`, `org_url`, `copyright_years` | The author node and the copyright line |
| `software_name`, `software_description`, `software_language`, `software_platform`, `software_licence_1`, `software_licence_2`, `software_repo` | The `SoftwareSourceCode` node |
| `nav_1_label` ... `nav_4_label`, `nav_N_url`, `nav_N_rel` | Header links |
| `foot_1_label` ... `foot_3_label`, `foot_N_url`, `foot_N_rel`, `foot_contrib_join`, `foot_contrib_label`, `foot_contrib_url`, `foot_licence`, `foot_built` | Footer links and copy |
| `language`, `hreflang`, `label_*` | Page language, its hreflang alternate, and every label the chrome prints |
| `eyebrow`, `headline`, `headline_id`, `lead`, `cta_1_*`, `cta_2_*`, `hero_img`, `hero_srcset`, `hero_img_width`, `hero_img_height`, `hero_img_alt`, `cta_home` | Per-page hero |
| `item_pub_date`, `last_build_date` | Optional microdata dates in the head |

## Sample content

`content/` is a generic workstation setup guide, "Your Project" at example.com: the guide, a troubleshooting appendix and the 404. Its picture is a drawn terminal window, and its Open Graph image is the theme screenshot (`banner_local`).

## Accessibility

- AAA contrast in light, dark and the system mode, measured from rendered pixels.
- Every link outside running text is at least 44 by 44 CSS px; the mode control names its state.
- Paragraphs sit 1.6 line heights apart (WCAG 1.4.8).
- Reflows at 320 px: command blocks wrap rather than scroll.
- `prefers-reduced-motion`, `prefers-contrast`, `forced-colors` and print styles.

## Fidelity gate

A site using these layouts checks this repository out at a pinned commit in CI and fails when its `_layouts/` differ from `themes/handbook/_layouts/`. Change the layouts here first, then run `make theme-sync` in the site and bump its pin.
