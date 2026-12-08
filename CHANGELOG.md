<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions
step by 0.0.1 per release. The full notes for each release live in
[`releases/`](releases/).

## [0.0.9] - Unreleased

### Added

- corrallib: a site-tier theme holding the corrallib.com layouts, the
  first of the portfolio sites to build from a theme in this gallery
  after sebastienrousseau. It carries the site's pages as English
  samples with French translations, and passes the gallery contrast
  gate with a new Display P3 block that the site adopts. It carries the
  gallery's 44px round mode control and 44px masthead links, which the
  AAA gate requires of every theme.
- jspassgen-site: the jspassgen.com layouts as a site-tier theme, built
  the same way. It is a separate design from the `jspassgen` gallery
  theme.
- audioanalyser: the audioanalyser.pro layouts as a site-tier theme,
  built the same way, with the site's sixteen pages in English and
  French. Its dark-mode Display P3 tokens gain about a tenth more chroma
  rather than a fifth, which would leave the P3 gamut.
- kyberlib: the kyberlib.com layouts as a site-tier theme, built the
  same way, with the site's seventeen pages in English and French. Its
  P3 tokens follow the same rule: a fifth more chroma in light mode, a
  tenth in dark mode.
- rustlogs: the rustlogs.com layouts as a site-tier theme, built the
  same way, with the site's seventeen pages in English and French. Its
  P3 tokens gain about a fifth more chroma, a little less for the
  light accent and its hover, which would otherwise leave the gamut.
- vrdlib: the vrdlib.com layouts as a site-tier theme, built the same
  way, with the site's seventeen pages in English and French. Its P3
  tokens gain a fifth more chroma in light mode and about a tenth in
  dark mode, where a fifth would leave the gamut.
- crypto-service: the crypto-service.co layouts as a site-tier theme.
  It is the PRISM design as pain001.com uses it, with the site's own
  additions and its thirty pages, in English only because the site has
  no other locale. It takes the gallery's mode control, and its tables
  scroll inside their wrapper on a phone; the site carries both.
- pain001: the pain001.com layouts as a site-tier theme: PRISM as the
  site defines it, with its demo, comparison, bank-evidence and contact
  layouts, its English pages, and a short page for each page the site
  generates at build time (message specifications, the example corpus,
  its other languages) that links to the live one. Its gallery run found
  standalone links under 44px, code blocks wider than a phone and an
  empty tab stop on the demo page, fixed in the layouts and so on the
  site. It keeps the site's SVG mode control, because the site's own
  gate rejects emoji in CSS `content`. Its layouts build the Contents
  rail the site adds after its build, and its tick marks, run-panel
  glow, select chevrons and figure reveal changed on the site so that
  axe can measure every text run: pa11y passes all 34 of its pages.
- eaglerex: the eaglerex.com layouts as a site-tier theme, ported from
  the site's Jekyll layouts with its seven pages and 404 in English. Its
  ride video, 8.5 MB in three formats on the site, is one 604 KiB
  960x540 file that starts after the page loads, never for reduced
  motion or Save-Data, behind a 44px pause button; its 2.4 to 3.5 MB PNG
  banners are 800 and 1600 pixel WebP. It adds the gallery's mode
  control and dark tokens, which the site had not had.
- camt053: the camt053.com layouts as a site-tier theme, derived from
  the pain001.com theme on the PRISM design without its demo,
  comparison, bank-evidence and contact layouts, with the site's nine
  pages and 404 in English only, as the site is. Every image loads from
  cloudcdn.pro.
- static-site-generator: the static-site-generator.com layouts as a
  site-tier theme: Velocity with the terracotta accent of the ssg logo,
  with the site's fourteen pages and 404 in English only, as the site
  is. It ships no images of its own: every image loads from
  cloudcdn.pro. It carries the site's security.txt, which its security
  page links.
- hshlib: the hshlib.com layouts as a site-tier theme, derived from
  the cipher theme, with the site's sixteen pages and 404 in English
  only, as the site is. cipher's MIT licence travels with it in
  LICENSES/.
- password-generator: the password-generator.pro layouts as a
  site-tier theme, adapted from the jspassgen.com theme, with the site's
  home and about pages in English, German, Spanish and French. The
  gallery adds a 404 page in each of the three other languages, which
  the translation gate requires; the site itself has only the English
  one. Every image loads from cloudcdn.pro.
- minifunctions: the minifunctions.com layouts as a site-tier theme,
  adapted from the password-generator.pro theme in rust orange, with the
  site's four pages in English, German, Spanish and French. As for
  password-generator, the gallery adds a 404 page in each of the three
  other languages and the header gains the generator's search slot.
  Every image loads from cloudcdn.pro.

### Changed

- The modes suite checks what the colour-mode control does, not how it
  is drawn: three states in order, an accessible name that carries the
  announced state, a 44px target, a choice that survives a reload, and
  the canvas each mode gives. It no longer requires Voxt's emoji glyphs
  and exact colours, which failed pain001's SVG control while it worked.
  A self-test runs it on a fixture control broken six ways.
- CI builds the themes against ssg 0.0.77 (was 0.0.72), the latest
  release; 0.0.76's code highlighting uses its own AAA token palette.
- Dependencies: cargo-binstall 1.29.0 in the build workflow, CodeQL
  actions 4.39.5, actions/setup-node 7.2.0, and @playwright/test 1.65.1,
  axe-core 4.14.1 and @axe-core/playwright 4.14.1 in `tests/responsive`
  (Dependabot #60, #61, #62, #65 and #67).
- kyberlib: the home page's "In numbers" block is recounted at
  kyberlib 0.0.21, the latest release. The four figures are unchanged.

### Fixed

- The crypto-service gallery card, in English and French, closes its
  `<article>`; the pain001 card had been nested inside it.
- rustlogs: the user manual links (footer, About, Getting started and
  the API guide, English and French) point at
  docs.rustlogs.com/manual/index.html, where rlg's docs build now
  publishes it; doc.rustlogs.com and the bare /manual/ both redirect.
- kyberlib and rustlogs: the API guide moves from /documentation/ to
  /guide/, with every link, the header panel, the footer and the French
  page following it. kyberlib.com and rustlogs.com redirect
  /documentation to their docs.* API reference, so a page there would
  be unreachable and leave a redirect in the sitemap and navigation.
- sebastienrousseau: the theme is the one sebastienrousseau.com runs
  again. The site reverted design v3 (site v0.0.36) on 12 November,
  after it rendered pages incorrectly in production, and has since
  pinned theme commits on a `site-pin/` line that never reached this
  branch: the gallery kept showing v3 and its demo pages for the v3
  menus. The theme now equals the site's pin (`feec851`, with the live
  clock and the Formspree newsletter form), plus the story hero image
  sizes from `15dd583`, which the pin line lacked.
  The hero's live clock is drawn by the site's Worker at
  `/api/clock/`; the demo ships the profile's two plain clock panels
  there (`assets/_root/api/clock/`), and both clock images carry
  `aria-hidden="true"`, the decorative marker ssg's WCAG 1.1.1 check
  reads, beside their empty `alt`. Phones (under 48em) no longer show the
  clock: there it was the hero's largest element and held Largest
  Contentful Paint at 2.7 s on Lighthouse CI's mobile profile. Hidden,
  its lazy images are never fetched.
- The "All N themes" return pill sits in the page flow after each theme
  demo instead of fixed to the bottom-left corner, where it covered a
  theme's own sticky or fixed content (pain001's section menu at
  1024x768). It is the last stop of the keyboard order.
- cipher: the home page sends 50885 bytes, 315 under the 50 KiB budget
  it had come within 4 bytes of. `main.js` loses `dockSearchButton()`
  and `styles.css` its `[data-ssg-search]` rule: ssg 0.0.77 puts its
  search button in the header slot at build time, so no built page has
  a slot left for either to act on.
- jspassgen: the header no longer shifts the page on load (CLS 0.028,
  now 0). `theme-init.js` was the only theme script loaded with `defer`,
  so the `no-js` header, with its navigation laid out as an open row,
  painted first and collapsed behind the menu button once the script ran.
  It now runs before first paint, as in every other theme, which also
  stops a saved dark mode flashing light. Lighthouse CI began failing on
  it with a newer Chrome; the shift was already there at `07dba63`.
- Responsive audit: a control inside a closed `<details>` is not
  measured. Chrome keeps its layout boxes but never paints it, and they
  sat over the next summary, which read as an overlap.
- validate.py no longer requires a site theme to ship
  `_layouts/skeletonic.min.css`. The Skeletonic core is the gallery
  archetypes' shared base and is only checked on them; a site theme
  ships its own design system, so the rule asked for a file nothing
  loads.
- jspassgen: without JavaScript the header links sat in one row beside
  the brand and ran past a 320px screen (WCAG 1.4.10); below 62rem they
  now take a row of their own and wrap.
- sebastienrousseau: the home credentials line counts packages with a
  `packages_published` KPI span, filled at build time like the numbers
  rail; it said "179 open-source packages" as plain text while the rail
  read 199.
- sebastienrousseau: the EPAA white paper links (13 layouts and the demo
  research pages) point at EPAA's new address; the old 2025/09 file
  returns 404. The papers page states the new file's size, 18.7 MB.
- sebastienrousseau: two or more buttons in a feature card wrap as a row
  with a 12px gap; on a phone they stacked with no space between them.
- Every theme with a `.section` rule (21 of them): the rule no longer
  reaches inside code blocks. The highlighter names brackets
  `punctuation section`, so each `(`, `)` and `{` took the section's
  vertical padding and its box covered the tokens on nearby lines.
  Nothing moved on screen, but axe could not measure the covered text
  and pa11y failed the jspassgen-site documentation pages. The selector
  is now `.section:where(:not(pre *))`, with the same specificity.
- Deploy: every theme's `.well-known/` folder (mcp.json, ai-plugin.json,
  security.txt) is published. The build artifact left hidden files out,
  so these returned 404 on the live site while `llms.txt` was served.
  The generator's working folders (.ssg, .ssg-cache, .meta) stay out.
- Responsive audit: a link wrapped in `<strong>` or `<em>` inside a
  sentence counts as inline for WCAG 2.5.8; only its direct parent was
  checked, so it was measured as a standalone target.
- CI: the focus suite runs as three jobs (`AAA_PART`); with the two new
  themes it ran past the 120-minute job limit as one.
- pain001: without JavaScript, below 64rem, the brand sits on the first
  row beside the search button and "Try it free". The open menu made the
  header 294px tall and the brand was centred on all of it, 125px below
  the two actions; the responsive audit reported the search trigger as
  `control-misaligned` at 768 and 820px. The actions now share a
  `.nav-actions` row, and the no-script header aligns to its first row.
- pain001: on the comparison layout below 48rem, the matrix becomes one
  card per question, each value under its column's name, and the
  section menu wraps in the page flow instead of pinning. Both scrolled
  sideways, and at 390px axe could not check the contrast of the two
  matrix columns and two menu links left half off screen (42 partly
  obscured items, now 0 from 320 to 1280px). The matrix no longer
  scrolls at any width, so its region drops its tab stop.
- AAA focus suite: every step of the walk (the Tab press, the frame
  wait and the probe) has a 20 s limit (`tests/aaa/stall.mjs`). Playwright
  gives `page.evaluate` and `keyboard.press` none, so a renderer that
  stopped painting or answering left a gallery-wide run pending with
  node and Chromium idle. A stalled step now fails with its page,
  viewport and tab, and `run.sh` retries the batch once in a fresh
  browser. The focus self-test plants both hangs and checks each fails
  by name.
- pain001: on phones (up to 30rem) the home hero card overlaps the
  photo by its own 1.5rem padding instead of 3rem. At 320px the
  photo's lower edge ran through the wrapped eyebrow; the text sat on
  the solid card, but axe reported it as partly obscured.

## [0.0.8] - Unreleased

### Added

- sebastienrousseau: design system v3 (spacing, rhythm, radii, surfaces,
  shadows, motion) and Inter on the first view (preloaded, `swap` over
  the metric-matched fallback, Inter 4.1 variable with `opsz`).
- sebastienrousseau: a seven-section home with one primary action, a
  "Work with me" nav item, a footer Contact column, Media kit and
  Changelog links, and a search box on the 404 page.

### Changed

- sebastienrousseau: the footer newsletter form, which put the reader's
  address in the URL, is a link to the newsletter; the contact form
  names its processors, redirects to `/thanks/` and pre-fills only the
  subject; the live clock moves from the home hero to Contact.

## [0.0.7] - Unreleased

### Added

- `make test`: unit tests for the scripts that rewrite built HTML, run first
  in `make check` and in CI.
- `scripts/resolve-ssg.sh`: one place that finds the `ssg` binary and fails
  when it differs from `.github/ssg-version`.
- A category filter on the gallery: one toggle button per category, with
  counts taken from the tiles. Without JavaScript every theme still shows.
- Every theme demo carries a fixed "All N themes" link back to the
  gallery, in English or French, with N counted from `themes/*/theme.toml`.
  The downloadable theme sources do not include it. Its CSS ships as its
  own fingerprinted stylesheet; the generator's bundles are not modified.
- `make check-sri`: every local `integrity` hash in the built site is
  recomputed from the file it pins.
- `make check-a11y-report`: the CI step that asserts each theme's
  generated accessibility report is clean now also runs in `make check`.

### Changed

- The sebastienrousseau theme takes the site's column layouts and type scale.
- The sebastienrousseau theme takes the site's design system v2: the
  shell stylesheet in `@layer legacy`, with `design-system.css` after it
  as the one source of the type scale.
- The generator pin moves to ssg 0.0.72.
- Every GitHub Action is pinned to a full commit SHA. Checkouts no longer
  keep the token, jobs have timeouts, and a deploy on `main` is never
  cancelled midway.
- The Pages artifact is uploaded straight after the build, before any
  npm-installed test tool runs.
- Dependabot groups its updates per ecosystem and may open up to ten PRs.
- `ssg-version.yml` opens its bump PR against the open release branch
  rather than `main`.

### Fixed

- Brand links, copy buttons and search triggers in 18 themes now have an
  accessible name that contains their visible text (WCAG 2.5.3), which axe
  4.14 reports and which had turned `main` red.
- The hero portrait preload under `/sebastienrousseau/` points at files
  that exist: `imagesrcset` is now re-based like `srcset`.
- The responsive overlap check measures each line box of a wrapped link,
  not its bounding rectangle, which reported links in running text as
  overlapping.
- A crates.io version string can no longer reach a shell script in CI
  unvalidated.
- The jspassgen header logo is an inline SVG hidden from assistive
  technology. ssg 0.0.72 reports its decorative `<img alt="">` as missing
  alt text, which failed the gate on every jspassgen page.
- `ruff check` passes on `scripts/` and `tests/unit/` again.
- The sebastienrousseau contact form's Send button keeps a border, so it
  stays visible in forced-colours mode (WCAG 1.4.11). The site carries the
  same fix.
- The browser gates are hermetic: every host but the local server and
  cloudcdn.pro resolves to "not found", so the site theme's Spotify
  embeds can no longer stall a page past the 30 s navigation timeout.
- The 1.4.4 clip check reports a clipped box only when it holds text,
  media or something focusable; a decorative layer of empty shapes has
  nothing to lose. `clip-selftest.mjs` pins both sides and runs first.
- Genre labels on the sebastienrousseau playlists page use `--ink-mute`
  instead of each lane's hue, several of which were below 4.5:1 on white
  (WCAG 1.4.3). The site carries the same fix.
- axe waits for entrance animations to finish before it measures, so a
  subtitle caught mid-fade is no longer reported as low contrast.
- The AAA target check applies WCAG 2.5.5's inline exception by the
  criterion's own test (an inline link whose block also holds words outside
  any control), whatever the markup's classes; `targets-selftest.mjs` pins
  both sides. The sebastienrousseau theme's standalone links (card CTAs,
  link rows, identifier and contact lists, single-link table cells) now
  have 44px targets, in the theme and the site.
- The responsive overlap check counts a control inside a fixed or sticky
  container as floating, as it already did for a fixed control itself.
- The focus-obscured check (WCAG 2.4.11/2.4.12) samples a link that wraps
  across lines fragment by fragment, so the words beside it no longer
  count as covering it; a self-test proves both directions.

## [0.0.6] - 2026-11-01

### Changed

- ssg, GitHub Actions, Playwright and axe-core dependencies bumped. See
  [releases/v0.0.6.md](releases/v0.0.6.md).

## [0.0.5] - 2026-11-01

See [releases/v0.0.5.md](releases/v0.0.5.md).

## [0.0.4] - 2026-09-27

See [releases/v0.0.4.md](releases/v0.0.4.md).

## [0.0.3] - 2026-09-21

See [releases/v0.0.3.md](releases/v0.0.3.md).

## [0.0.2] - 2026-09-13

See [releases/v0.0.2.md](releases/v0.0.2.md).

## [0.0.1] - 2026-08-13

See [releases/v0.0.1.md](releases/v0.0.1.md).

[0.0.9]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.8...feat/v0.0.9
[0.0.8]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.7...v0.0.8
[0.0.7]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.6...feat/v0.0.7
[0.0.6]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.5...v0.0.6
[0.0.5]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.4...v0.0.5
[0.0.4]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.3...v0.0.4
[0.0.3]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.2...v0.0.3
[0.0.2]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.1...v0.0.2
[0.0.1]: https://github.com/sebastienrousseau/ssg-themes.github.io/releases/tag/v0.0.1
