# Almanac

A site-tier theme for a daily-content archive: one short entry a day, set large in a serif on an opaque paper card over a full-screen photograph; a dated page for every day and a canonical page for every entry; an archive grouped by theme; quiet prose pages; and a not-found page. A plain top bar carries up to three links, the search slot and a three-state colour mode control. Light, dark and Display P3 tokens are gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/almanac/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site builds from these layouts and keeps its own brand in its own config and front matter, never in the theme.

## Build a local copy

The following steps were verified on Linux with Python 3, `unzip` and ssg
0.0.77. Download the [ZIP archive](https://themes.static-site-generator.com/downloads/almanac.zip)
and place it in an empty working directory as `almanac.zip`:

```sh
mkdir -p themes
unzip almanac.zip -d themes
ssg build -f themes/almanac/ssg.toml
python3 -m http.server 8000 --directory public/almanac
```

Open `http://localhost:8000/` and stop the server with Ctrl+C. If `ssg` is
not found, install the generator and check your PATH. Set `base_url` in
`themes/almanac/ssg.toml` to your production HTTPS address before publishing,
then rebuild and upload the contents of `public/almanac/` to your host. Root
links assume the site is hosted at the domain root. Test navigation, search,
the archive and both colour modes after deployment.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (one image host from front matter), Open Graph, icons, JSON-LD (`WebSite`, `WebPage`), the photograph, `{{> header}}`, main region, `{{> footer}}` |
| `_layouts/header.html`, `footer.html` | Top bar with the brand, up to three links, the search slot and the mode control; footer with the copyright line, up to three links and the SSG credit |
| `_layouts/partials/csp.html`, `partials/backdrop.html` | The Content-Security-Policy, and the one rule that sets a page's photograph |
| `_layouts/index.html`, `quote.html` | Today's entry, and a dated or canonical entry page: the entry on its card over the photograph |
| `_layouts/page.html`, `404.html` | Prose page (the archive and about pages) and the not-found page |
| `_layouts/styles.css` | Design tokens (light, dark, Display P3) and components; no framework |
| `_layouts/theme-init.js`, `main.js` | Applies a stored mode before first paint; the system, light and dark mode control |

`content/` holds the sample: a featured entry, one dated page, six entry pages, the archive, an about page and a 404, in English. The sample does not rotate entries automatically; update the featured content and publication dates when you publish. There is no `assets/` directory: the sample loads its one photograph from cloudcdn.pro.

## Writing an entry

An entry page's body is Markdown: an optional date line, then the entry as a level-one heading inside a block quote, then the attribution.

```markdown
12 January 2026

> # Begin with the smallest useful task.
>
> Almanac
```

## Branding a site with front matter

The layouts read the page's own front matter only, so a site sets these keys on every page (a site that generates its pages writes them from one place):

| Key | Used for | Required |
| --- | --- | --- |
| `brand_name` | Wordmark in the top bar | yes |
| `og_type` | Open Graph type (`website` or `article`) | yes |
| `banner` | The page's full-screen photograph (absolute URL), shown from 48rem wide; without it, and on narrower screens, the page sits on plain paper | no |
| `social_image` | Open Graph, Twitter card and JSON-LD image (absolute URL) | no |
| `img_origin` | The one extra origin the CSP allows for images | with `banner` or icons |
| `icon_ico`, `touch_icon` | Favicon and apple-touch-icon (absolute URLs) | no |
| `theme_color_light`, `theme_color_dark` | `theme-color` meta per colour scheme | yes |
| `copyright_year`, `copyright_holder` | Footer copyright line | yes |
| `home_label` | The not-found page's link home | 404 only |
| `feature_label`, `feature_intro`, `feature_description`, `feature_action_label`, `feature_action_url`, `feature_entry_label`, `feature_entry_url` | Optional homepage introduction and links | no |
| `collection_label`, `collection_title`, `collection_description`, `collection_1_title` ... `collection_3_url` | Optional homepage collection cards | no |
| `nav_1_label` ... `nav_3_label`, `nav_N_url` | Top bar links | no |
| `foot_1_label` ... `foot_3_label`, `foot_N_url` | Footer links | no |

## Colour modes

`theme-init.js` runs in the head and applies a stored choice before first paint; without one the page follows the operating system. The control in the top bar cycles system, light and dark and stores the choice. Without script the page is complete and follows the operating system.

## Accessibility

Text never sits on the photograph: the top bar, the entry card and the footer are opaque, so every run of text has a flat, known ground and the contrast gates measure it. The photograph is decoration, painted by CSS, and carries no meaning. Every link and control is at least 44 by 44 pixels.

## Known limits

- **Root-only.** Links in front matter are root-absolute (`/archive/`); the gallery build re-bases them under `/almanac/`.
- **English only.**
- **Search.** The generator adds its search button to the slot in the top bar.
