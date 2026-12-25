# Club

A site-tier theme for multi-sport clubs (cycling, running, boxing and room for more): a club bar with five section links, one "Book a free taster" action and a three-colour sport ribbon, a full-height session video on the home page, sport pages, a combined weekly timetable, membership, events and results, coaches and volunteers, safety and beginners, kit and the clubhouse, on cobalt-and-flame light and dark tokens gated at WCAG AAA. Spacing, type and layout follow the golden ratio.

- **Demo:** <https://themes.static-site-generator.com/club/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site builds from these layouts and keeps its own brand in its own config and front matter, never in the theme.

The demo club, Club, is fictional: its sessions, prices, results, coaches and sponsors are examples.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, social tags, hreflang, JSON-LD (`SportsOrganization`, `WebSite`, `WebPage`, `Article` on pages that set `article`, `BreadcrumbList` on pages that set `crumb`), `{{> header}}`, main region, `{{> footer}}` |
| `_layouts/header.html` | The club bar (theme mark, five links, call to action, search slot, mode control) when `nav_1_label` is set; otherwise the earlier corner controls |
| `_layouts/footer.html` | Link columns when `footer_columns` is set; otherwise the policy line. Both keep the optional note and the SSG credit |
| `_layouts/index.html` | Home: video hero with eyebrow, headline, lead, two calls to action, the scroll arrow and the pause button; then the page body |
| `_layouts/page.html`, `404.html` | Content page with an optional 3:1 banner, and the not-found page |
| `_layouts/styles.css` | Design tokens and components |
| `_layouts/main.js`, `theme-init.js` | Mode control and the background video |

`content/` holds twenty sample pages and a 404 in English: home, cycling, running, boxing, timetable, membership, safety and beginners, kit, events and results, coaches and volunteers, visit, contact (taster booking), about, sponsors, training plans, strength and conditioning, the credit page and three policy pages. The old `/rides/` page is now `/cycling/`, with a redirect.

## Branding a site with front matter

The layouts read the page's own front matter only, so a site sets these keys on every page (the home page also sets the hero keys):

| Key | Used for | Required |
| --- | --- | --- |
| `brand_name` | `og:site_name`, JSON-LD names, the bar and crest labels | yes |
| `brand_alt_name`, `brand_slogan` | JSON-LD `alternateName` and `slogan` | no |
| `sport` | JSON-LD `sport` of the `SportsOrganization`; `Cycling` when unset | no |
| `founding_date`, `founding_location` | JSON-LD `foundingDate` and `foundingLocation` | no |
| `same_as` | One profile URL for JSON-LD `sameAs` | no |
| `logo_path` | JSON-LD `logo`, a path below the site URL | no |
| `touch_icon_path` | `apple-touch-icon`, a path below the site root | no |
| `logo_on_light`, `logo_on_dark`, `logo_width`, `logo_height` | Crest images for the earlier centred masthead | no |
| `brand_mark` | Text wordmark: the crest when there is no crest image, and the club-bar roundel; when unset the club bar shows the theme mark | no |
| `social_image`, `social_image_width`, `social_image_height`, `social_image_alt` | Open Graph and Twitter card image (absolute URL) | no |
| `footer_note` | Footer line (raw HTML) | no |
| `nav_1_label`/`nav_1_url` to `nav_5_label`/`nav_5_url`, `nav_cta_label`/`nav_cta_url` | The club bar. Without `nav_1_label` the earlier corner controls and centred crest render | no |
| `footer_columns` | Link columns for the earlier cycling page set (`/rides/`, `/membership/`, `/safety/`, `/kit/`, `/news/`, `/sponsors/`, `/contact/`, `/about/`, `/training-plans/`, `/workout-routines/` and the policy pages) | no |
| `footer_sports` | Multi-sport link columns instead (`/cycling/`, `/running/`, `/boxing/`, `/timetable/`, `/coaches/`, `/visit/` and the club and policy pages); wins over `footer_columns` | no |
| `crumb` | The page's name in the `BreadcrumbList` | no |
| `form_origin` | An extra `form-action` origin in the CSP, for the contact form's service | no |
| `video` | Shows the pause control | home only |
| `video_webm`, `video_mp4`, `video_poster_url` | Home video as full URLs (AV1 WebM, H.264 MP4, poster) | home only |
| `video_webm_960`, `video_mp4_960`, `video_webm_1280`, `video_mp4_1280` | Optional smaller renditions of the home video as full URLs, served up to 48em and 90em wide | home only |
| `video_poster_1200` | Optional 1200 px still frame as a full URL, served up to 90em wide; wider screens get `video_poster_url` | home only |
| `video_poster_portrait` | Optional 2:3 crop of the still frame as a full URL, served to portrait screens; needs `video_poster_1200` | home only |
| `video_src`, `video_poster` | The earlier single MP4 and poster, as paths below the site root; used when `video_mp4` is unset | home only |
| `hero_cta_label`/`hero_cta_url`, `hero_cta2_label`/`hero_cta2_url` | The hero's primary and secondary buttons (club bar on) | home only |
| `arrow_target`, `arrow_label` | Hero arrow: the id it scrolls to and its accessible name; left out when `arrow_target` is unset | home only |
| `banner_url`, `banner_alt` | Banner as a CDN path stem; the layout adds `-640`, `-1200` and `-1920.webp` | no |
| `banner` | The earlier banner stem under `assets/images/backgrounds/`; used when `banner_url` is unset | no |

## Page components

The sample pages build their sections from classes in `styles.css`, so a club site can reuse them in its own Markdown: `.sports` and `.sport` (sport cards; `.s-cycling`, `.s-running`, `.s-boxing` set the sport colour), `.week` and `.session` (the seven-day grid), `.calendar.timetable` (the detailed table with a day row per `tbody`), `.split` (61.8/38.2 photo and copy), `.rounds` (numbered first-session steps), `.people` and `.person` (coaches), `.place` and `.hours` (the clubhouse), `.facts` (a sport page's key figures), `.tier` (membership), `.news-list` and `.closing`. A sport's colour is always printed beside its name, never alone. Icons are inlined beonux glyphs.

## The background video

The sample video is a 13.7 second loop with no audio, served from cloudcdn.pro in two encodings at 1920x1080: AV1 in WebM (2.4 MiB, about 1.4 Mbit/s) and H.264 High in MP4 (3.3 MiB, about 2 Mbit/s) for browsers without AV1. The poster is a 1920x1080 WebP of the first frame (91 KiB).

- The video is cover-scaled to the viewport, so it needs at least as many pixels as the screen is tall in device pixels. The earlier 960x540 file at 0.36 Mbit/s was stretched two to five times on most screens, which is why it looked soft.
- `main.js` plays it after the `load` event, and never when the visitor asks for reduced motion or reduced data, or the browser sends Save-Data: those visitors see the poster only. It pauses when reduced motion is switched on mid-visit, and while the hero is off screen.
- Once it plays, a 44px pause button appears on the video (WCAG 2.2.2).
- In the club hero the video is dimmed to 72 percent and a scrim adds 56 percent black under the text, so white text keeps at least 7.9:1 on any frame. The earlier hero dims the whole frame to 34 percent.

The CSP allows images and media from the site's own host and from cloudcdn.pro.

## Known limits

- **Root-only.** Links and assets use `{{site_path}}`; the gallery build serves them under `/club/`.
- **English only.**
- **Search.** The generator adds its search button to the slot in the club bar or corner controls.
- **Edge headers.** The CSP the generator writes to `_headers` for Netlify or Cloudflare has no `media-src`, so a site deployed with those headers must add `media-src 'self' https://cloudcdn.pro` for a CDN video.
