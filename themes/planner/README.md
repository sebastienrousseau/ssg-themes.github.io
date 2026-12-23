# Planner

A site-tier theme for short reflections: a spacious featured page, a separate landscape image and reading column for each entry, an archive grouped by theme, quiet prose pages and a not-found page. A plain top bar carries up to three links, the search slot and a three-state colour mode control. Light, dark and Display P3 tokens are gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/planner/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site builds from these layouts and keeps its own brand in its own config and front matter, never in the theme.

## Build a local copy

The following steps were verified on Linux with Python 3, `unzip` and ssg
0.0.77. Download the [ZIP archive](https://themes.static-site-generator.com/downloads/planner.zip)
and place it in an empty working directory as `planner.zip`:

```sh
mkdir -p themes
unzip planner.zip -d themes
ssg build -f themes/planner/ssg.toml
python3 themes/planner/sitemap.py public/planner/sitemap.xml
python3 -m http.server 8000 --directory public/planner
```

Open `http://localhost:8000/` and stop the server with Ctrl+C. If `ssg` is
not found, install the generator and check your PATH. Set `base_url` in
`themes/planner/ssg.toml` to your production HTTPS address before publishing,
then rebuild and upload the contents of `public/planner/` to your host. Root
links assume the site is hosted at the domain root. Test navigation, search,
the archive and both colour modes after deployment. The sitemap step lists the built pages using their canonical URLs and omits
unverified modification dates from ssg 0.0.77. Add dates only when you can
supply the actual date of each page’s significant changes.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (one image host from front matter), Open Graph, icons, JSON-LD (`WebSite`, `WebPage`), `{{> header}}`, main region, `{{> footer}}` |
| `_layouts/header.html`, `footer.html` | Top bar with the brand, up to three links, the search slot and the mode control; footer with the copyright line, up to three links and the "Made with Static Site Generator" link |
| `_layouts/partials/csp.html`, `partials/backdrop.html` | The Content-Security-Policy, and the one rule that sets a page's photograph |
| `_layouts/index.html`, `quote.html` | Today's entry and a dated or canonical entry page, with a separate photograph and reading column |
| `_layouts/page.html`, `404.html` | Prose page (the archive and about pages) and the not-found page |
| `_layouts/styles.css` | Design tokens (light, dark, Display P3) and components; no framework |
| `_layouts/theme-init.js`, `main.js` | Applies a stored mode before first paint; the system, light and dark mode control |

`content/` holds the sample: a featured entry, one dated page, six entry pages, the archive, an about page and a 404, in English. The sample does not rotate entries automatically; update the featured content and publication dates when you publish. There is no `assets/` directory: the sample loads its photographs from cloudcdn.pro.

## Writing an entry

An entry page's body is Markdown: an optional date line, then the entry as a level-one heading inside a block quote, then the attribution.

```markdown
12 January 2026

> # Begin with the smallest useful task.
>
> Planner
```

## Branding a site with front matter

The layouts read the page's own front matter only, so a site sets these keys on every page (a site that generates its pages writes them from one place):

| Key | Used for | Required |
| --- | --- | --- |
| `brand_name` | Wordmark in the top bar | yes |
| `og_type` | Open Graph type (`website` or `article`) | yes |
| `banner` | The page's photograph (absolute URL), shown in a separate frame; article and prose pages omit the frame when it is absent | no |
| `social_image` | Open Graph, Twitter card and JSON-LD image (absolute URL) | no |
| `img_origin` | The one extra origin the CSP allows for images | with `banner` or icons |
| `icon_ico`, `touch_icon` | Favicon and apple-touch-icon (absolute URLs) | no |
| `theme_color_light`, `theme_color_dark` | `theme-color` meta per colour scheme | yes |
| `theme-color` | Colour used by the generator in the web app manifest | yes |
| `copyright_year`, `copyright_holder` | Footer copyright line | yes |
| `home_label` | The not-found page's link home | 404 only |
| `feature_label`, `feature_intro`, `feature_description`, `feature_action_label`, `feature_action_url`, `feature_download_label`, `feature_download_url`, `feature_entry_label`, `feature_entry_url` | Optional homepage introduction and links | no |
| `collection_label`, `collection_title`, `collection_description`, `collection_1_title` ... `collection_3_url` | Optional homepage collection cards | no |
| `nav_1_label` ... `nav_3_label`, `nav_N_url` | Top bar links | no |
| `foot_1_label` ... `foot_3_label`, `foot_N_url` | Footer links | no |
| `slug_made_with`, `label_made_with` | Path and text of the footer credit link; default `made-with-static-site-generator/` and "Made with Static Site Generator" | no |

## Colour modes

`theme-init.js` runs in the head and applies a stored choice before first paint; without one the page follows the operating system. The control in the top bar cycles system, light and dark and stores the choice. Without script the page is complete and follows the operating system.

## Accessibility

Text never sits on the photograph: the top bar, the reading area and the footer are opaque, so every run of text has a flat, known ground and the contrast gates measure it. Photographs are decorative and separated from the reading column. Each page uses the same image in light, dark and system appearances. Every link and control is at least 44 by 44 pixels.

## Known limits

- **Root-only.** Links in front matter are root-absolute (`/archive/`); the gallery build re-bases them under `/planner/`.
- **English only.**
- **Search.** The generator adds its search button to the slot in the top bar.
