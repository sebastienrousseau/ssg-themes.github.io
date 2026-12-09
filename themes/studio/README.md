# Studio

A site-tier theme for a small studio or agency: a white top bar with up to three links, the search slot and a three-state colour mode control; a deep navy hero band with an uppercase eyebrow, a headline, a lead and two calls to action; warm paper prose pages; a contact form; and a not-found page. Light, dark and Display P3 tokens are gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/studio/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site builds from these layouts and keeps its own brand in its own config and front matter, never in the theme.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (one image host and one form host, both from front matter), social image, icons, JSON-LD (`WebSite`, the organisation, `WebPage`), `{{> header}}`, main region, `{{> footer}}` |
| `_layouts/header.html`, `footer.html` | Top bar with the brand, up to three links, the search slot and the mode control; footer with the logo, copyright line, up to five links and the SSG credit |
| `_layouts/index.html` | Home: hero band with up to two calls to action, then the page body |
| `_layouts/page.html`, `contact.html`, `404.html` | Content page, contact page with its form, and the not-found page |
| `_layouts/styles.css` | Design tokens (light, dark, Display P3) and components; no framework |
| `_layouts/theme-init.js`, `main.js` | Applies a stored mode before first paint; the system, light and dark mode control |

`content/` holds seven sample pages, a 404 included, in English. There is no `assets/` directory: the sample shows a text wordmark and loads its one social image from cloudcdn.pro.

## Branding a site with front matter

The layouts read the page's own front matter only, so a site sets these keys on every page:

| Key | Used for | Required |
| --- | --- | --- |
| `brand_name` | Wordmark, RSS title, JSON-LD names, logo alt text | yes |
| `logo` | Logo image URL in the top bar and footer; without it the wordmark shows alone | no |
| `icon_svg`, `icon_ico`, `touch_icon` | Favicons and the apple-touch-icon (absolute URLs) | no |
| `org_type`, `org_description`, `org_logo` | JSON-LD organisation type (for example `ProfessionalService`), description and logo | `org_type`, `org_description` |
| `social_image`, `social_image_width`, `social_image_height`, `social_image_alt` | Open Graph and Twitter card image | no |
| `theme_color` | `theme-color` meta | yes |
| `img_origin`, `form_origin` | The one extra origin the CSP allows for images and for form posts | no |
| `copyright_year`, `copyright_holder` | Footer copyright line | yes |
| `nav_1_label` ... `nav_3_label`, `nav_N_url`, `nav_N_current` | Top bar links; `nav_N_current: true` marks the current page | no |
| `foot_1_label` ... `foot_5_label`, `foot_N_url` | Footer links | no |
| `cta_1_label`, `cta_1_url`, `cta_2_label`, `cta_2_url` | Home hero buttons | home only |
| `form_action` | Contact form endpoint | contact only |
| `eyebrow`, `headline`, `lead` | Hero text on every page | yes |

## Colour modes

`theme-init.js` runs in the head and applies a stored choice before first paint; without one the page follows the operating system. The control in the top bar cycles system, light and dark and stores the choice. Without script the page is complete and follows the operating system.

## Known limits

- **Root-only.** Links in front matter are root-absolute (`/about/`); the gallery build re-bases them under `/studio/`.
- **English only.**
- **Search.** The generator adds its search button to the slot in the top bar.
