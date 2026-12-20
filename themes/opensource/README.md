# Opensource

A launch site theme for a developer tool: the Velocity layout set with a terracotta accent. One base layout with a sticky top bar and the generator's search slot, a home page with a command sample, figures, feature and command cards and a release-verification section, documentation-style content pages, a contact form and a 404, on light and dark tokens gated at WCAG AAA. The sample product is a neutral command-line tool called Launch (`launch`), a fictional sample shared with the theme's name.

- **Demo:** <https://themes.static-site-generator.com/opensource/>
- **Licence:** MIT, sample content included (Velocity, from this repository, is MIT too)
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. Its layouts are the ones a live site builds from; the site keeps its own brand in its own front matter and content, never in the theme.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, Open Graph image, feeds, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the brand, menu toggle, search slot and mode control; footer with feature, docs, project and site links, the copyright line and the generator credit |
| `_layouts/index.html`, `page.html`, `contact.html`, `404.html` | The four page layouts |
| `_layouts/styles.css`, `skeletonic.min.css` | Velocity's tokens and components with the terracotta accent; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | Runtime |

`content/` holds sixteen English sample pages and a 404. The theme is single-locale.

## Branding a site with front matter

The layouts hold no site name, logo, URL or copyright holder. The template engine sees only a page's own front matter, so a site sets these keys on every page:

| Key | Used for |
| --- | --- |
| `brand_mark`, `brand_name` | The header mark and wordmark; `brand_name` also names the WebSite JSON-LD node and the feed links |
| `nav_extra_label`, `nav_extra_url` | One extra link in the header and the footer's docs column |
| `og_image`, `og_image_width`, `og_image_height` | The default Open Graph and Twitter card |
| `favicon_url`, `touch_icon_url` | Optional: an SVG favicon and an Apple touch icon |
| `form_origin` | The extra origin the CSP `form-action` allows |
| `app_id`, `app_name`, `app_alternate_name` (optional), `app_description`, `app_os`, `app_language`, `app_license` | The SoftwareApplication JSON-LD node; `app_license` is raw JSON (a quoted URL or an array of them) |
| `repo_url`, `repo_label`, `package_url`, `package_label`, `api_url` | Source, package and API reference links, in the footer, the home page and JSON-LD |
| `author_name`, `author_url`, `author_same_as` | The Person JSON-LD node |
| `migration_label` | The footer link to `migration/` |
| `foot_feature_1_anchor` to `foot_feature_6_anchor`, `foot_feature_1_label` to `foot_feature_6_label` | The footer's six links into `features/` |
| `copyright_year`, `copyright_url`, `copyright_holder`, `licence_note` | The footer's legal line |

The contact page also sets `form_action`, the URL the form posts to. The home page sets its own copy: `hero_code_caption`, `hero_code`, `numbers_title`, `numbers_lead`, `metric_1_value` to `metric_4_title`, `features_eyebrow`, `features_title`, `features_lead`, `feature_1_title` to `feature_6_link` (each with `_title`, `_text`, `_href`, `_link`), `commands_eyebrow`, `commands_title`, `commands_lead`, `command_1_badge` to `command_3_link` (each with `_badge`, `_title`, `_text`, `_href`, `_link`), `trust_eyebrow`, `trust_title`, `trust_lead`, `trust_text` and `trust_1_value` to `trust_4_title`. The `_href` values are paths relative to the site root, such as `features/#plugins`.

## Images

The default social card is a stock image on cloudcdn.pro; the page CSP's `img-src` names that host. The theme ships no logo or favicon of its own.

## Known limits

- **Root-only.** Links in content are root-absolute. The gallery build re-bases them onto `/opensource/` (`scripts/rebase_links.py`).
- **English only.**
- **Sample form.** The contact form posts to an example.com address; a site sets `form_action` and `form_origin` to its own endpoint.
