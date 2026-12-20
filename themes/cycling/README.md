# Cycling

A site-tier theme for a cycling and training club: a home page with a full-height ride video behind the club crest or a text wordmark and card links to the club's pages, a content page with a banner photograph, and a not-found page, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/cycling/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site builds from these layouts and keeps its own brand in its own config and front matter, never in the theme.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, social tags, hreflang, JSON-LD (`SportsOrganization`, `WebSite`, `WebPage`, and `Article` on pages that set `article`), `{{> header}}`, main region, `{{> footer}}` |
| `_layouts/header.html`, `footer.html` | Corner controls (search slot, video pause, mode); footer with an optional note, policy links and the SSG credit |
| `_layouts/index.html` | Home: video hero, crest or wordmark, headline, then the page body (the sample puts its cards there) |
| `_layouts/page.html`, `404.html` | Content page with an optional banner, and the not-found page |
| `_layouts/styles.css` | Design tokens and components |
| `_layouts/main.js`, `theme-init.js` | Mode control and the background video |

`content/` holds seven sample pages and a 404 in English. `assets/_root/` holds the arrow, the banner photographs and the sample video with its poster, published at the root.

## Branding a site with front matter

The layouts read the page's own front matter only, so a site sets these keys on every page (the home page also sets the video keys):

| Key | Used for | Required |
| --- | --- | --- |
| `brand_name` | `og:site_name`, JSON-LD names, the crest link label and caption | yes |
| `brand_alt_name`, `brand_slogan` | JSON-LD `alternateName` and `slogan` | no |
| `founding_date`, `founding_location` | JSON-LD `foundingDate` and `foundingLocation` | no |
| `same_as` | One profile URL for JSON-LD `sameAs` | no |
| `logo_path` | JSON-LD `logo`, a path below the site URL | no |
| `touch_icon_path` | `apple-touch-icon`, a path below the site root | no |
| `logo_on_light`, `logo_on_dark`, `logo_width`, `logo_height` | Crest images below the site root; the home hero uses `logo_on_dark` | no |
| `brand_mark` | Text wordmark shown in the crest link when there is no crest image | no |
| `social_image`, `social_image_width`, `social_image_height`, `social_image_alt` | Open Graph and Twitter card image (absolute URL) | no |
| `footer_note` | Footer line before the policy links (raw HTML) | no |
| `video`, `video_src`, `video_poster` | Home video: `video` shows the pause control; the other two are paths below the site root | home only |
| `arrow_target`, `arrow_label` | Home hero arrow: the id of the element it scrolls to, and its accessible name; the arrow is left out when `arrow_target` is unset | home only |

The sample sets `brand_mark` instead of crest images, and points `social_image` at a stock photograph on cloudcdn.pro.

## The background video

The sample video is one 960x540 H.264 file of 604 KiB with no audio, and the home page first shows its poster, a 35 KB WebP:

- `main.js` plays the video after the `load` event, and never when the visitor asks for reduced motion or the browser sends Save-Data.
- Once it plays, a 44px pause button appears beside the mode control (WCAG 2.2.2).
- It is dimmed to 34 percent brightness, so white text keeps at least 7:1 on every frame.

The CSP allows media from the site's own host only, so `video_src` and `video_poster` are same-origin paths.

## Banner photographs

Pages set `banner` (a file stem under `assets/images/backgrounds/`) and `banner_alt`; the layout loads the 800 and 1600 pixel WebP files by `srcset`.

## Known limits

- **Root-only.** Links and assets use `{{site_path}}`; the gallery build serves them under `/cycling/`.
- **English only.**
- **Search.** The generator adds its search button to the slot in the corner controls.
