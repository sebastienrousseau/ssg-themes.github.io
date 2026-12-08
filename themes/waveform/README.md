# Waveform

A site-tier theme for an animation library with live demos: a home page with canvas demos beside short copy; an examples gallery of cards that each hold a live canvas with its own pause button; guide and API pages with code samples on a navy ground, option tables and questions; and a not-found page. The top bar carries up to eight links, the search slot, a repository link, the three-state colour mode control and a call to action. Light, dark and Display P3 tokens are gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/waveform/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.77+
- **Tier:** site theme. A live site builds from these layouts and keeps its own brand in its own config and front matter, never in the theme.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (one image host from front matter), Open Graph, icons, `{{> header}}`, main region, `{{> footer}}`, then the page scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the brand, up to eight links behind a menu button on narrow screens, the search slot, a repository link, the mode control and a call to action; footer with up to six links, the copyright line and the SSG credit |
| `_layouts/partials/csp.html`, `jsonld.html`, `scripts.html` | The Content-Security-Policy; the `WebSite`, `SoftwareApplication` (when `app_name` is set) and `WebPage` structured data; up to three page scripts and the wave regions script |
| `_layouts/index.html`, `page.html` | The home page and a wide page (galleries, playgrounds): the content at full width |
| `_layouts/doc.html` | A guide or reference page: the content at a reading measure |
| `_layouts/404.html` | The not-found page, with a link home |
| `_layouts/styles.css` | Design tokens (light, dark, Display P3) and components; no framework |
| `_layouts/theme-init.js`, `main.js` | Applies a stored mode before first paint; the mode control, the menu button and the current-page marker |
| `_layouts/waves.js` | The theme's animation regions: a live sine-wave canvas in every `figure[data-wave]` |

`content/` holds the sample: a home page, an examples gallery, a guide, an API reference and a 404, in English. There is no `assets/` directory and no image: the sample needs none.

## Animation regions

A canvas is an animation region. It sits on its own opaque stage, and its caption and controls sit below it, never on it, so every run of text has a flat, known ground. A region from `waves.js` looks like this:

```html
<figure class="wave-stage" data-wave data-amplitude="28" data-wavelength="160" data-speed="0.03" data-layers="2">
  <canvas role="img" aria-label="Two sine waves drifting past each other"></canvas>
  <figcaption>Two layers, each at its own speed.</figcaption>
</figure>
```

Set `wave_regions: "true"` on a page that has one. The script adds a Pause animation / Play animation button to each region (WCAG 2.2.2), draws one still frame and waits for Play when the visitor asks for reduced motion, stops drawing a region that is off screen, and takes its colours from the `--wave-1` to `--wave-3` tokens, so the waves follow the colour mode.

A site that draws with its own animation library uses `.demo-canvas` for the same opaque stage, and loads the library, its demos and any helper with `script_1` to `script_4`. Its library must honour reduced motion and give each long animation a pause control in the same way.

## Branding a site with front matter

The layouts read the page's own front matter only, so a site sets these keys on every page (a site that has many pages writes them from one place with a script):

| Key | Used for | Required |
| --- | --- | --- |
| `brand_name` | Wordmark in the top bar, structured data | yes |
| `brand_logo`, `brand_logo_alt` | Logo beside the wordmark (absolute URL) and its text alternative | no |
| `og_type` | Open Graph type (`website` or `article`) | yes |
| `social_image`, `social_image_alt` | Open Graph and Twitter card image (absolute URL) | no |
| `img_origin` | The one extra origin the CSP allows for images | with any image |
| `icon_ico`, `icon_svg`, `touch_icon` | Favicons and apple-touch-icon (absolute URLs) | no |
| `theme_color_light`, `theme_color_dark` | `theme-color` meta per colour scheme | yes |
| `nav_1_label` ... `nav_8_label`, `nav_N_url` | Top bar links | no |
| `repo_label`, `repo_url` | Repository link in the top bar | no |
| `cta_label`, `cta_url` | Call to action in the top bar | no |
| `foot_1_label` ... `foot_6_label`, `foot_N_url` | Footer links | no |
| `copyright_year`, `copyright_holder`, `licence_note` | Footer copyright line | the first two |
| `home_label` | The not-found page's link home | 404 only |
| `app_name`, `app_description`, `app_version`, `app_download_url`, `app_license_url` | `SoftwareApplication` structured data | no |
| `script_1` ... `script_4` | Same-origin page scripts, in order and deferred | no |
| `wave_regions` | Load `waves.js` for the page's `figure[data-wave]` regions | no |

## Colour modes

`theme-init.js` runs in the head and applies a stored choice before first paint; without one the page follows the operating system. The control in the top bar cycles system, light and dark, stores the choice, and its accessible name carries the current state ("Colour theme: Dark"). Without script the page is complete, the navigation stays open, and the page follows the operating system.

## Accessibility

Every colour is flat and every surface opaque, so the contrast gates measure each run of text against a known ground. Code samples wrap at any width instead of scrolling the page. Every link and control is at least 44 by 44 pixels. Paragraphs after running text sit 1.5 line-heights apart (WCAG 1.4.8). The search shortcut hint is hidden, so the search button's visible text matches its name.

## Known limits

- **Root-only.** Links in front matter are root-absolute (`/examples/`); the gallery build re-bases them under `/waveform/`.
- **English only.**
- **Search.** The generator adds its search button to the slot in the top bar.
