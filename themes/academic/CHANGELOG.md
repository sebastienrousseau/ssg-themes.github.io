# Changelog

All notable changes to the Academic theme are recorded here. The format
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Changed

- Home layout and sample home pages cap `<main>` at seven `<section>`
  regions and promote "Get in touch" (`ui_get_in_touch`) as the single
  primary `.pill` call to action in both the hero and the closing banner.

- The layouts follow the reference profile site again: announcement
  bar, the four-menu header and footer with an RSS link, the profile
  home shell (sidebar card, kicker, credentials and actions), the
  slate dark palette, breadcrumbs on section and article pages, and the
  article furniture (eyebrow, deck, topic tags, byline, banner, rails).
  Every new piece sits behind an optional key; `INTEGRATION.md` lists
  the copy list, the key map and a checklist for a live site.
- The home page mirrors the reference sections with fictional content:
  read-as lens, featured working paper, an Example Toolkit terminal,
  sample figures, latest cards, three series and the newsletter band.
- `portrait_url` and `portrait_url_large` are replaced by
  `portrait_small` and `portrait_large`.

- The site name, header brand, home heading, page titles and `WebSite`
  structured data read "Academic", the theme's own name; Nora Valcourt
  stays the fictional person the profile is about.
- Type uses Skeletonic's system stacks (SF Pro on Apple devices, the
  platform interface face elsewhere) for text, display and code. The
  self-hosted Inter, Newsreader, JetBrains Mono and Noto files,
  `fonts.css`, the webfont warm-up in `main.js` and `theme-init.js`,
  and `tools/limit_font_axes.py` are removed. A live site that synced
  these layouts no longer requests `/fonts/fonts.css`.
- The header and footer take optional translated labels, links and
  menu HTML (`nav_menu`, `footer_cols`, `ui_*` and friends, listed in the
  README). French pages set them, so their menu, footer and controls are
  French and link to French pages; unset, the English output is unchanged.
- The colour-scheme control, menu button, submenu chevrons, search,
  back-to-top and "ask an assistant" icons are beonux glyphs, replacing
  emoji and hand-drawn paths.
- The Speaking, Case studies, Library, Topics, Tags and open-source hub
  sample pages, English and French, carry full sample content in place
  of one-paragraph stubs, and the home page's "From the desk" cards point
  at an article, a report and a workshop rather than at section pages.
- The `project` and `playlist` heroes take their heading, accessible
  name and call-to-action labels from optional front-matter keys, so a
  French or product page no longer repeats the built-in English heading.
  Unset, both layouts render the same built-in English hero.
- Every sample page has its own title (30 to 60 characters, `<topic> |
  Alex Morgan`), description (70 to 160) and heading, unique across
  the gallery and between English and French.
- The theme is anonymous and named for its purpose: a personal profile
  site. The layouts name no site, person, product or host. The site's
  name, URL, product links, portrait, icons, social links, newsletter
  and contact form endpoints, disclosure line, CSP hosts, home-page
  copy, contact-page copy, playlist board and site-wide JSON-LD graph
  all come from page front matter; the README lists every key.
- The sample content is a fictional person, Alex Morgan, in short
  English and French pages that exercise every layout. The sample
  content is MIT.
- The hero portrait, client logos, store badge and favicon that shipped
  under `assets/` are gone; images come from the image CDN.
- `main.js` reads the lens titles' name from the header wordmark, and
  tracks paper downloads from a `data-paper-id` attribute.
- The 12-column editorial grid classes are `.ed-grid-12` and
  `.ed-col-*`.
- `fonts.css` is MIT; the font files it loads stay under the SIL Open
  Font License 1.1.
- The home hero shows a clock panel per colour scheme
  (`/api/clock/clock-dark.svg`, `/api/clock/clock-light.svg`), lazy
  images in place of the inline clock and its script.
- Playlist players load only when the reader presses play, so the page
  sends nothing to the player's host on load.
- Design system v2: `base.html` wraps the shell stylesheet in
  `@layer legacy { ... }` and appends `design-system.css` unlayered
  through `{{> partials/ds}}`: one column system and one fluid type
  scale across every layout.
- Every layout loads `/_csp/web-vitals.js` (first-party Core Web
  Vitals) after `main.js`.
- The self-hosted variable fonts carry only the weights their
  `@font-face` rules declare; a first view renders in metric-matched
  system faces and later views use the webfonts from the start.

### Removed

- The 33 one-page language editions. The theme ships English and French
  only, paired page for page; the old `/academic/<locale>/` and
  `/academic/fr/<locale>/` URLs redirect to the English and French homes.

### Fixed

- Nothing escapes a 320 px viewport; the header's utility group uses
  tighter gaps below 375 px.
- The home page no longer shifts when its "Read as" control appears.
- Links to ask an AI assistant and card title links are 44 px targets.
- The eyebrow in dark sections meets AAA over the closing photograph.
- Revealed sections end on `filter: none` and `transform: none`, so no
  stacking context outlives the reveal.
- The service worker registers only where the theme is served from the
  host root.

## [1.2.1] - 2026-10-06

### Changed

- The theme meets the gallery's design contract: a three-state
  colour-scheme control (`#mode-toggle`), 44 px targets for every
  navigation, footer, card, chip, breadcrumb and credential link,
  inline-block prose links, 3:2 card and featured media frames, no line
  clamps on titles and excerpts, closed `details` hidden with
  `visibility`, decorative clipping with `overflow: clip`, 12 px table
  headers and code blocks that wrap.
- `ssg.toml` sets `no_taxonomy_pages = true`; the samples carry their
  own tags landing.

### Fixed

- Text on photographs and gradients meets AAA, measured from rendered
  pixels.
- The demo's self-hosted fonts load under the gallery path.
- Focus stays in view when it enters the reCAPTCHA widget; the loader
  skips a placeholder site key.
- The on-request playlist loader builds the embed URL from the playlist
  id in the link's href instead of a data attribute.
- The gallery demo resolves under its sub-path through
  `scripts/rebase_links.py`.

### Added

- First release: one shell (`base.html`, `header.html`, `footer.html`,
  `styles.css`) and twelve layouts that extend it.
- `tools/extract_from_site.py` and `tools/flatten.py`: flat layouts in,
  theme out, and back, byte for byte.
