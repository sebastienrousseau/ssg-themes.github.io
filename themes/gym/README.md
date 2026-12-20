# Gym

A site theme for a boxing gym or sports club: a martial-arts school, a running or rowing club, a personal-training studio. The sample is Kilnyard Boxing Club, a fictional club. A top bar with the address and two direct telephone lines; a split hero with one primary action, a free first session; this week's classes as a seven-day timetable; a bento of classes; the first session round by round with the safety rules; coach cards; membership plans at clearly labelled sample prices; the address and opening hours; common questions and a closing call to action. Content pages cover classes, the full timetable, membership, beginners and safety, opening hours and directions, coaches and a booking form. Near-black bands, heavy uppercase type, a gold accent in dark mode and a deep red one in light mode, light and dark modes at WCAG AAA, Display P3 on wide-gamut screens, and no webfont.

- **Demo:** <https://themes.static-site-generator.com/gym/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.77+
- **Tier:** site theme. These are the production layouts of a live site, kept byte-identical to it by that site's CI; every brand string comes from front matter, so the layouts name no club.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, Open Graph, LocalBusiness structured data, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html` | Optional top bar (address and two telephone lines), brand, five navigation links and a call to action, search slot and the System / Light / Dark mode control |
| `_layouts/footer.html` | Brand and description, up to three link columns, the legal line and the generator credit |
| `_layouts/index.html` | Home: the page's own sections (see below) |
| `_layouts/page.html` | Content pages: breadcrumb, eyebrow, heading, lead, then prose |
| `_layouts/contact.html` | The enquiry page: the content shell with the form styles |
| `_layouts/404.html` | Not found, `noindex` |
| `_layouts/styles.css` | Tokens (light, dark, Display P3, the always-dark `--band-*` set), layout and components |
| `_layouts/theme-init.js`, `main.js` | Mode before first paint; navigation, search docking, the mode control and keyboard-reachable wide tables |

## Front matter

ssg passes page front matter, not config keys, to layouts, and a layout cannot read a nested key, so the site-wide values sit flat in every page. Keep them once in a TOML file of strings and write them into each page with a script: the site this theme comes from keeps `brand.toml` and runs `scripts/brand_sync.py` before every build, which fails when a page is stale. A key left empty drops what it drives.

| Key | Used for |
| --- | --- |
| `name`, `short_name`, `tagline`, `author`, `language`, `og_locale` | Brand text, metadata and the web manifest |
| `logo`, `favicon`, `icon_32`, `icon_16`, `touch_icon` | The header and footer mark, and the icons |
| `banner` (per page), `social_image` | The page's Open Graph image, and the club's image in structured data |
| `image_origin`, `form_origin` | The one extra host the CSP allows for images, and the one an enquiry form may post to |
| `site_url`, `org_type`, `org_description`, `telephone`, `price_range` | Structured data (`org_type` is the schema.org type: `ExerciseGym`, `SportsClub`, ...) |
| `hours_1` to `hours_4` (optional) | Opening hours in structured data, as schema.org `openingHours` text (`Mo-Th 06:00-21:00`); unset, nothing is emitted |
| `street_address`, `locality`, `region`, `postal_code`, `country` | Postal address |
| `latitude`, `longitude`, `geo_region`, `geo_placename` | Map position and the geo meta tags |
| `coach_1_*`, `coach_2_*` (`name`, `title`, `tel`, `image`, `id`, `bio`) | Coaches in structured data |
| `offer_catalog`, `offer_1_*` to `offer_3_*` (`name`, `desc`) | Programmes in structured data |
| `topbar_aria`, `topbar_label`, `topbar_text`, `contact_1_*`, `contact_2_*` (`label`, `tel`, `display`) | The top bar |
| `nav_1_label`/`nav_1_url` to `nav_5_*`, `nav_cta_label`/`nav_cta_url` | The navigation |
| `footer_about`, `owner`, `owner_url`, `copyright_year`, `legal_note` | The footer description and legal line |
| `footer_1_title`, `footer_1_1_label`/`footer_1_1_url` ... `footer_3_5_*` | Three footer columns of up to five links |
| `title`, `description`, `eyebrow`, `headline`, `lead`, `crumb` (per page) | The masthead of a content page and its breadcrumb |

## Home page sections

`index.html` renders the page body only, and the sample `content/index.md` builds the home page from raw HTML sections with these classes:

- `gym-hero` with `hero-split`: `pill`, the page's one `h1` (an `em` inside it takes the accent), `hero-lead`, `actions` (`primary`, `secondary-btn`), `hero-assurances`, and a `hero-media` figure with its `figcaption`.
- `trust-strip`: four `li`, each a `b` figure and a `span` line.
- `hero-media` takes `hero-portrait` for a portrait photograph, cropped square.
- `gym-week`: `section-heading`, then an `ol.week-grid` of days, each an `h3` and a list of `li.session` (`time`, a `span` class name, `span.level`). A `p.section-link` closes any home section with one text link.
- `gym-bento`: `section-heading`, then `.bento` of `article` tiles (`svg.tile-icon`, `h3`, one sentence); the first, `tile-lead`, takes a photograph and a `tile-body`, and spans two columns and two rows.
- `gym-plans`: `section-heading`, then `.plan-grid` of `article.plan` (`h3` or `h2.plan-name`, `p.plan-price` with a `b` figure, `p.plan-text`, a list; `plan-featured` and `p.plan-tag` mark one). The same markup works inside a content page.
- `gym-visit`: `section-heading`, then `.visit-grid` of `.visit-card` (an `address`, `p.visit-call`, or `dl.hours`).
- `safety-list`: a list of short safety rules, placed after the `process-grid`.
- `gym-stage` with `stage-split`: an `image-shell` holding an image and a `consultation-card` (an optional `video-drawer` disclosure goes inside), and a `pathway-grid` of `pathway-box` (add `alt` for the second rule colour).
- `gym-features`: `section-heading`, then `three-cells` of `article` (image, `cell-body` with `tier`, `h3`, text and a list).
- `gym-process`: `process-grid` of four `article` with a `phase` label.
- `gym-coaches`: `coach-grid` of `article` with `coach-header` (`trainer-portrait` image or `trainer-initials`), `badge-row` and `actions`.
- `gym-faq`: `faq-layout` with `details`.
- `gym-closing`: the closing band.

`kicker` is the small label with a dot used above headings. Photographs sit beside or above text, never behind it, so every text colour is measured against one flat ground.

## Known limits

- **Root-only.** Links in the layouts and the sample are root-absolute, as on the live site. The gallery build re-bases them onto `/gym/` (`scripts/rebase_links.py`).
- **English only.** The fixed labels (Menu, Home, Skip to main content) are English.
- **Two coaches, three programmes.** Structured data has slots for two coaches and three programmes; the home page sections themselves take any number.
