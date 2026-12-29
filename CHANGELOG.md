<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions
step by 0.0.1 per release. The full notes for each release live in
[`releases/`](releases/).

## [Unreleased]

### Changed

- The Cloudflare Workers say what they are: `ssg-themes` is now
  `static-site-generator-themes` and `ssg-themes-preview` is now
  `static-site-generator-themes-preview`. The route and the site are
  unchanged.

## [0.0.9] - 2026-12-26

### Changed

- The page of every theme, and the demos of App, Docs, Generator and IDE,
  describe themselves to search engines as a creative work instead of a software
  app. Google needs a rating or a review for an app, and the themes have none.

- The demos of CLI, Opensource, Platform, Science and Security describe their
  sample product as source code, the schema.org type for a repository and its
  language.

### Added

- `make check-schema` checks every structured data field against the fields
  schema.org gives its type, and what Google requires of it. The score out of
  ten uses the same check. It finds 526 faults in the 0.0.8 build and none in
  this one.

### Removed

- Front matter keys that only fed the old type: `app_os` in App,
  `app_category` in Security, `software_category` and `software_features` in
  Platform. A site that still sets them builds as before.

### Fixed

- Dashboard's side menu and tables no longer move as the page loads: the
  shortcut button, the filter bar and the sort buttons are in the page from the
  start.

- Specification no longer gives its source code a `logo`, a field schema.org
  does not allow there.

## [0.0.8] - 2026-12-26

### Added

- A page for every theme, in English and French: full-screen, dark and phone
  pictures, its main elements linked to their place in the demo, its colours,
  tags, facts, downloads and three similar themes.

- Search on the gallery by word, category, tag and colour. The address keeps
  the choice, so a filtered list can be shared.

- Copy written for each theme's page: a search title and description, a
  headline, three reasons to choose it, a caption for every picture, and the
  three commands that start a site.

- A score out of ten for every indexable page, measured on the built site and
  proved in Lean 4. CI stops a release in which one page loses one point, and
  now also runs the search audit, which was a manual command before.

- GOVERNANCE.md, SUPPORT.md, CITATION.cff, KEYS.asc, CODEOWNERS, issue and
  pull request templates, and the architecture, policies, benchmarks and
  website documents.

### Changed

- The site is served by Cloudflare Workers instead of GitHub Pages. Each pull
  request gets a preview, and 1,711 retired addresses answer with a permanent
  redirect instead of a page that redirects.

- Eleven categories that do not overlap replace the old six, and each theme has
  exactly one. Tags are read from the built demo by a rule.

- The gallery, README.md and llms.txt list the themes A to Z.

- 208 sample pages of the demos, such as thank-you pages and one-post tag lists,
  ask not to be indexed: each has fewer than 150 words, or is the translation
  of one that has. 504 pages stay in the sitemap.

- README.md follows the standard template, and CI checks its sections.

### Fixed

- 56 pages with a translation named no other language in their head, and their
  language menu led to the home page.

- Header labels in Advisor, Consulting, Generator, Product and Platform no longer
  break in the middle of a word on tablets and small laptops.

- Generator no longer shifts by a few pixels as it draws its first phrase.

- Structured data in 22 themes and the gallery described the whole site with
  the text of the current page.

- 19 descriptions shorter than 110 characters.

- The French headers of Advisor and Generator no longer widen the page for a
  reader who increases the text spacing.

- Generator paints before it unpacks its word list, and unpacks it in short
  slices, so neither the first paint nor a tap waits for it.

- Gallery pages fetch a picture only when it comes near the screen, at the size
  it is shown. The gallery home used to fetch 21 pictures before any scrolling.

- The page-weight gate counts every stylesheet and script a page loads. It had
  missed the main ones, so the published figures were too low and the 20 KB
  limit did not hold. The limit is now 30 KB, and 45 KB for Generator.

## [0.0.7] - 2026-12-26

### Changed

- Load every theme photograph, preview and favicon from CloudCDN, and fail
  a build that loads an image or video from anywhere else.

- Serve lighter photographs on the Advisor, Blog, Ecommerce, Investment and
  Portfolio home pages, and draw the Fold texture in Research and
  Investment with CSS instead of a photograph.

- Serve Club's hero video and still at a size that fits the screen, with an
  upright crop of the still for phones and tablets.

- Show the Ecommerce home page's products as four equal cards.

### Added

- Ecommerce: a "Show results" button that applies the shop filters.

### Fixed

- Club: the timetables use valid table markup. In 0.0.6 their attributes
  carried stray backslashes, so browsers dropped the row styling and spans.

- Generator: the card holds room for the drawn phrase and its strength line,
  so the options no longer move when the script fills them in, or on each
  new phrase, at any phone or tablet width.

- CLI and Science: the install tabs and panels take their final shape before
  the script runs, so the page no longer shifts as it loads.

- Give text over photographs, gradients and translucent bars a solid ground
  in Academic, Club, Dashboard, Docs, Generator, Investment, Opensource and
  Payments, so its contrast can be measured by every checker.

- pa11y no longer skips the forty or so selectors that 0.0.6 hid from it.
  Text drawn over Research's sky and Opensource's closing glow is still
  skipped, because axe cannot read a gradient; the gradient gate measures
  its contrast from rendered pixels instead.

- Keep long French words and the French headers inside narrow screens in
  Audio, Opensource and Science.

- Academic: the projects page's rotating title no longer clips at 200% text
  size; its words roll through one line instead of a hidden column.

- Ecommerce: a product photograph that fails to load no longer widens its
  card past a phone's screen.

- Retired themes redirect their not-found pages without stubbing over a
  renamed theme's own.

## [0.0.6] - 2026-12-23

### Changed

- Redesign `themes/payments` with an institutional pure-white (`#ffffff`),
  cool-platinum (`#f2f3f5`), obsidian (`#101318`), signal-red (`#db0011`),
  and AAA-crimson (`#99000c` / `#ff9ea5`) palette with Display P3 tokens and
  tailored architectural corners.

- Refine `themes/academic` with 4px-quantized Fibonacci-Golden (`phi`)
  spatial containment on `.newsletter-band`, non-link role credentials,
  Bento tag directory cards, Reader View `<section>` promotion for post leads
  and author cards, and shared `.ap-lang` flag-to-label separation across
  all 30 themes.

- Enforce universal `>= 44x44px` standalone touch targets across all 30
  themes and the showcase gallery (`accounting`, `ai`, `app`, `dashboard`,
  `data`, `generator`, `opensource`, `academic`, and `showcase`), and add
  Lean 4 formal design-system proofs in `.github/lean/DesignSystemProofs.lean`.

- Align Avela’s light and dark interface colours with its logo and remove
  the unrelated decorative mark from the introduction.

- Refine Avela’s proportional spacing and align its artwork and terminal
  accents with the blue and violet mark.

- Clarify Avela’s sample content and improve page-specific search titles.

- Give the AI assistant demo the Avela name and a distinct mark.

- Replace generic demo navigation names with descriptive theme identities.

- Align the Assistant terminal and footer with the landing-page grid.

- Give Assistant and Waveform clearer introductions and balanced
  typography for their distinct documentation purposes.

- Retire the duplicate Velocity starter and redirect its demo to Kaishi.

- Make Profile follow an explicit light or dark choice, and give the
  scorecard and Syntax support controls accessible target sizes.

- Give Fleet an editorial repository workspace, Entropy a centered
  comparison of seeded sequences, and Enclave a dark ML-KEM product stage.

- Refine headline rhythm across all 59 themes, add CloudCDN photography
  to selected demos, and recapture the complete preview set.
- Show each theme's SSG scorecard in the catalogue and require all ten
  checks to pass on every theme before a full build can publish.

- Share an audited Skeletonic Core across all themes, and use its spacing
  ratio and drawn system, light and dark icons in the shared theme chrome.
- Give every theme a distinct use case and search listing, replace shared
  demo layouts and articles, and refresh previews for the revised themes.
- Verify each sitemap URL against its published canonical URL and rebase
  sample permalinks for the public catalogue.
- Keep the independent masthead styles of nine existing site themes and make
  Voxt code samples wrap within the reading column.

### Added

- Enclave: the layouts now match the kyberlib.com site. The home page
  reads as a product page with optional highlights, how-it-works,
  why-now, pillars and research sections; `for-banks.html` and
  `why.html` are new optional layouts; and Security, Benchmarks, FAQ
  and For banks can each open a menu panel. Every new section and panel
  renders only when its front matter keys are set, so a site without
  them keeps the previous plain links. The keys are listed in
  `themes/enclave/README.md`.

### Removed

- Retire 21 themes from the gallery: Apex, Cipher, Curio, Digest,
  Document, Handbook, Intent, Journal, Kaishi, Noir, Passkey, Pipeline,
  Quill, Scaffold, Signal, Syntax, Toolkit, Vault, Visage, Vista and
  Waveform. Each old path, and its French root, redirects to the closest
  kept theme; their download archives are no longer published. Waveform's
  demos now live in Audio, and its examples, getting started and API
  pages redirect to Audio's matching pages.

- Retire seven more themes, leaving thirty in the gallery: Cryptography
  (to Security), Agency (to Consulting), Gym (to Club),
  Fintech (to Payments), and Manual, API and Library (to Docs, the one
  documentation theme). Their old paths, French roots, deep pages and the
  older slugs renamed to them (KyberLib, Keystone, Lapis and the rest)
  redirect to the closest kept page.

- Rename Cycling to Club, one sports club theme for cycling, running,
  boxing and other sports. /cycling/ and its pages redirect to Club.

- Give every theme's sample its theme's own name as its brand (Shoal is
  now CLI, Penwick Research, Joinery SaaS, Virel Payments and so on),
  including package, command and script names derived from it. Academic
  and Consulting keep their fictional person as the subject.

### Fixed

- Enclave: the menu collapses into the drawer below 75rem instead of
  64rem, so the French menu no longer overflows at 1,024px, and the
  contact fields and home page detail stack no longer overflow at
  320px.

- Scaffold: the stylesheet passes Stylelint's standard rules, which
  Codacy reports on every site built from the theme. Rules with several
  declarations on one line are written one per line, blank lines and
  colour and media notation follow the standard, and nine rules move so
  no selector follows a more specific one for the same element. The
  font stack names `system-ui` in place of `BlinkMacSystemFont`, its
  older alias in Chrome; Firefox, which ignored the alias, now uses the
  system font too. Computed styles in Chrome match the previous build
  on all 14 pages at 400 and 1280 px in light, dark and forced modes,
  hover states included.
- Scaffold: `main.js` loads as a module (`type="module"`), which is
  deferred and strict by definition, so it no longer carries a
  `'use strict'` that Biome reports as redundant. The colour toggle,
  navigation drawer and search button behave as before on every page.
- Tests: the Avela search-index test checks its FAQ and configuration
  URLs with `assertLessEqual`, which names both sets when it fails
  (CodeQL alert 26).

### Dependencies

- `@playwright/test` 1.66.0 for the browser gates (Dependabot #80);
  cargo-binstall 1.30.0 and codeql-action 4.39.7, which fixes
  GHSA-r4rr-x8p7-qv2x (Dependabot #81).

## [0.0.5] - 2026-12-12

Everything since 0.0.4. Iterations numbered 0.0.5 to 0.0.13 were
merged into `main` but never tagged, so they ship together here. See
[releases/v0.0.5.md](releases/v0.0.5.md).

### Added

- Fourteen site-tier themes, each the layouts of a live site, named for
  what they are for rather than for the site: Fleet (a command-line tool
  for many repositories), Keystone (a JavaScript library), Spectrum (an
  audio and signal tool), Enclave (a cryptography library), Journal (a
  logging library), Entropy (a random-number library), Vault (a security
  service on the PRISM design), Remit (a payments and finance product on
  PRISM, with demo, comparison, evidence and contact layouts), Ride (a
  cycling and training club, with a full-height ride video), Statement
  (a bank-statement parser on PRISM), Launch (a developer-tool launch
  site on the Velocity layouts), Digest (a hashing library, derived from
  Cipher, whose MIT licence travels with it in `LICENSES/`), Passkey (a
  password app in English, German, Spanish and French) and Toolkit (a
  utility library's documentation in the same four languages). Each
  passes the gallery contrast gate, several with a Display P3 block
  that restates the accent and focus tokens with more chroma at
  unchanged luminance, and each carries the gallery's 44px round mode
  control and 44px masthead links, which the AAA gate requires of
  every theme. Every image loads from cloudcdn.pro.
- Ride's ride video is one 604 KiB 960x540 file that starts after the
  page loads, never for reduced motion or Save-Data, behind a 44px
  pause button, and its banners are 800 and 1600 pixel WebP. It adds
  the gallery's mode control and dark tokens.
- Passkey and Toolkit add a 404 page in each of their three other
  languages, which the translation gate requires; Toolkit's header
  gains the generator's search slot.
- Remit's layouts build their own Contents rail, and its tick marks,
  run-panel glow, select chevrons and figure reveal let axe measure
  every text run: pa11y passes all of its pages. Its gallery run found
  standalone links under 44px, code blocks wider than a phone and an
  empty tab stop on the demo page, all fixed in the layouts. It keeps
  an SVG mode control rather than emoji in CSS `content`.
- Metadata: documentation site for a developer library, with a hero
  home page and code terminal, guide and reference pages, a filterable
  FAQ, a contact form, an offline page and a 404. The layouts are
  anonymous: the site name, logo, icons, navigation, footer links,
  copyright holder and software facts are front matter, so a site keeps
  its brand in its own content. The sample is a generic library at
  example.com.
- Orbit: a company home with a family of products, a long product page
  and documentation pages, from the production layouts of a live site.
  The theme is anonymous: every name, logo, card image and link comes
  from front matter, and the sample content is generic and MIT. One
  shell, one header and one footer serve both the company chrome and a
  product's chrome. English only.
- Specimen: a typeface specimen site, with a navy hero, one row per
  weight and style of the family, a right-to-left page for a second
  script, a prose page and a 404. The layouts are anonymous: the site
  name, logo, links, typeface facts, font stylesheets and copyright
  holder are front matter, and the family on show is one custom
  property. The sample is a generic typeface at example.com and ships
  no font files, so the gallery shows it in the system sans-serif.

- Studio: a small studio or agency site, from the production layouts
  of a live site. One shell with header and footer partials, the
  gallery's three-state colour mode control and token vocabulary, and
  light, dark and Display P3 tokens gated at AAA, the navy hero's own
  inks included. The theme is anonymous: every name, logo, link and
  the image and form hosts come from front matter, and the seven
  sample pages are generic and MIT. English only.
- Syntax: a site-tier theme for a parser library with an in-browser
  playground, from the layouts of a live library site. Every brand
  string is front matter; the playground runs whichever engine module
  front matter names, and the theme ships a small MIT demo engine. AAA
  colour in light and dark (the tokens are the colours the page
  renders), a Display P3 accent, the three-state mode control, and
  44px targets throughout.
- Pipeline: an anonymous documentation theme for a content pipeline or
  developer library, on the archetype tier (no site allowances). A glass
  top bar with the search slot and the three-way mode control, a hero
  home page with a terminal panel, docs pages with breadcrumbs, an FAQ
  filter, a contact form, an offline page and a 404. The site name, logo,
  author, licence line and the image and form origins in the CSP all
  come from front matter, so a site keeps its brand in its own content
  and its `_layouts/` stay identical to the theme. MIT, sample content
  included.
- Scaffold: documentation site for a CSS framework published in many
  languages, with a glass top bar, centred page headings over one
  raised content card, a contact form, a thank-you page, an offline
  page and a 404. The layouts are anonymous: the site name, logo,
  icons, navigation, footer links, interface labels, copyright holder
  and software facts are front matter, and `text_dir` sets right-to-left
  pages. The sample is a generic framework at example.com in English
  and French.
- Almanac: a daily-content archive, from the production layouts of a
  live site. One shell with header and footer partials, the gallery's
  three-state colour mode control and token vocabulary, and light,
  dark and Display P3 tokens gated at AAA. Each entry sits on an
  opaque paper card over a full-screen photograph that CSS paints,
  so no text is laid on the image. The theme is anonymous: every
  name, icon, link, photograph and image host comes from front
  matter, and the eleven sample pages are generic and MIT. English
  only.
- Document: a documentation site for a document-format library with a
  playground, with a language menu, a hero home page with code tabs and
  a comparison table, docs pages with a sidebar, breadcrumbs, contents
  and pager, an in-browser playground page and a 404. The layouts are
  anonymous: the site name, links, labels, software facts, images and
  copyright holder are front matter. The sample is a generic library at
  example.com in English and French, and its playground checks that a
  document is well-formed with a small scanner that never turns the
  input into markup.

- Keyless: a product site for a passwordless security tool, from the
  production layouts of a live site. One shell with header and footer
  partials, a hero with the mark and the brand word, bento feature
  cards, linked deep-dive cards, an FAQ, a download call to action, a
  guide page and a 404, on light, dark and Display P3 tokens gated at
  AAA. The layouts are anonymous: the name, mark, links, product facts
  and copyright holder are front matter, and the image host is one key.
  The sample is a generic tool at example.com. English only.
- Arena: a sports and fitness training club, from the production
  layouts of a live site. One shell with header and footer partials,
  the gallery's three-state colour mode control and token vocabulary,
  and light, dark and Display P3 tokens gated at AAA. The hero sets
  its photograph beside the copy, and every band is one flat colour,
  so no text is laid on an image or a gradient. The theme is
  anonymous: every name, telephone line, coach, link and photograph
  comes from front matter, and the nine sample pages are generic and
  MIT. English only.
- Assistant: documentation for an AI assistant product in many
  locales, from the layouts of a live site: a top bar with search,
  version and language menus and the three-state mode control, a
  collapsible section sidebar that opens the current page's group,
  docs pages with a table of contents, breadcrumbs and previous and
  next links, a landing page with an interactive terminal demo whose
  replies are page content, and an offline search and ask dialog over
  same-origin indexes. One shell with header and footer partials
  replaces per-locale copies of every layout: the brand, links, sidebar
  and every interface label are front matter, written into each page
  by the theme's `scripts/sync-chrome.py` from one `chrome/chrome.toml`.
  The sample is a generic assistant at example.com in English and
  French.
- Settlement: a multilingual product theme for payments and finance
  tools, from the production layouts of a live site made anonymous. A
  mega menu with a `<details>` language menu, a terminal hero with four
  linked proof figures, long-form pages with on-page contents and code
  copy, and an app layout for tools that run in the browser, on one
  shared base with header and footer partials and AAA light, dark and
  Display P3 tokens. Every brand string, link and label is front matter,
  and the image host is one key. English and French samples.
- Workspace: a site-tier theme for an in-browser app and validator, on
  PRISM, from the layouts of a live site. A three-column workspace
  (sources, one input dispatched by what it is, exports), a tabbed
  playground, a product home page with a notice band, a notice page
  with a countdown, a contact form and content pages. The layouts are
  anonymous: the brand, navigation panel, footer columns, form host and
  the app's own scripts are front matter, and the sample ships a small
  MIT demo app. AAA colour in light and dark and 44px targets.
- Waveform: a product site for an animation library with live
  demos, from the production layouts of a live site. One shell with
  header and footer partials, the gallery's three-state colour mode
  control and token vocabulary, and light, dark and Display P3 tokens
  gated at AAA. Every canvas is an animation region on its own opaque
  stage, with its caption and a pause button below it; motion stops
  for reduced motion and off screen. The theme is anonymous: every
  name, icon, link, script and image host comes from front matter,
  and the five sample pages are generic and MIT. English only.

- Handbook: a single-page setup guide, with a soft hero, two calls
  to action and an optional picture, the whole guide in one reading
  column with wrapping command blocks, an appendix page and a 404. The
  layouts are anonymous: the site name, links, images, software facts
  and copyright holder are front matter. The sample is a generic
  workstation setup guide at example.com.
- Manual: a multi-page technical guide, from the production layouts
  of a live installation guide. A hero home page with feature cards,
  guide pages with a grouped section sidebar, breadcrumbs, an in-page
  contents list and a pager, tip, warning and danger callouts, prose
  pages and a 404. The layouts are anonymous: the site name, logo,
  links, sidebar, images and copyright holder are front matter. Light,
  dark and Display P3 tokens gated at AAA; the sample is a generic
  laptop-installation guide at example.com, MIT like the layouts.
- Counsel: an executive advisory, studio and research-note portfolio,
  from the production layouts of a live advisory and research
  publication. A translucent sticky top bar, a split portrait hero,
  alternating full-bleed practice and timeline sections, long-form
  research notes with share actions and a print QR citation box, and a
  progressive contact intake form with email-reveal fallback, in
  English and French. The layouts are anonymous: every brand string,
  monogram, portrait path, social link and copyright holder comes from
  front matter. Light, dark and Display P3 tokens gated at AAA.
- Lapis: library documentation in Luminous Blue, the WGSN x Coloro
  Colour of the Year 2027 (Coloro 125-28-38, read as #13427c). It keeps
  the Document theme's layouts and front matter, so a Document site
  moves to it with a theme sync, and gives them a new face: centred
  links and a call-to-action pill, a navy home banner with artwork,
  code tabs drawn as a terminal window, and navy bands over every page.
  The navy grounds carry their own tokens, held at AAA in both schemes.

- sebastienrousseau: design system v3 (spacing, rhythm, radii, surfaces,
  shadows, motion) and Inter on the first view (preloaded, `swap` over
  the metric-matched fallback, Inter 4.1 variable with `opsz`).
- sebastienrousseau: a seven-section home with one primary action, a
  "Work with me" nav item, a footer Contact column, Media kit and
  Changelog links, and a search box on the 404 page.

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

- Every brand-named theme is renamed and made anonymous: its name says
  what it is for, and its manifests, README, sample content in every
  language, screenshots and layouts carry no site, product, person or
  company name. A site keeps its own brand in its own config and front
  matter. The renames are audioanalyser to spectrum, corrallib to fleet,
  crypto-service to vault, eaglerex to ride, jspassgen to passphrase,
  jspassgen-site to keystone, kyberlib to enclave, pain001 to remit,
  rustlogs to journal, sebastienrousseau to profile, vrdlib to entropy,
  passmcp to relay, camt053 to statement, static-site-generator to
  launch, hshlib to digest, password-generator to passkey and
  minifunctions to toolkit. The slugs already deployed keep a redirect
  stub at their old path and their old download URLs, both gated by
  `validate.py`.
- The modes suite checks what the colour-mode control does, not how it
  is drawn: three states in order, an accessible name that carries the
  announced state, a 44px target, a choice that survives a reload, and
  the canvas each mode gives. It no longer requires Voxt's emoji glyphs
  and exact colours, which failed Remit's SVG control while it worked.
  A self-test runs it on a fixture control broken six ways.
- CI builds the themes against ssg 0.0.77 (was 0.0.72), the latest
  release; 0.0.76's code highlighting uses its own AAA token palette.
- Dependencies: cargo-binstall 1.29.0 in the build workflow, CodeQL
  actions 4.39.5, actions/setup-node 7.2.0, and @playwright/test 1.65.1,
  axe-core 4.14.1 and @axe-core/playwright 4.14.1 in `tests/responsive`
  (Dependabot #60, #61, #62, #65 and #67).

- sebastienrousseau: the footer newsletter form, which put the reader's
  address in the URL, is a link to the newsletter; the contact form
  names its processors, redirects to `/thanks/` and pre-fills only the
  subject; the live clock moves from the home hero to Contact.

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

- ssg, GitHub Actions, Playwright and axe-core dependencies bumped.

### Fixed

- Document: the copy-as-Markdown button's hover state drew the accent
  on `--line`, under 2:1 in both schemes. It now uses `--surface-soft`,
  above 8:1.
- The Vault gallery card, in English and French, closes its
  `<article>`; the Remit card had been nested inside it.
- Enclave and Journal: the API guide moves from /documentation/ to
  /guide/, with every link, the header panel, the footer and the French
  page following it; their sites redirect /documentation to an API
  reference, so a page there would be unreachable.
- Profile: the theme is the one its site runs again, after the site
  reverted a design that rendered pages incorrectly in production; the
  gallery had kept showing the reverted design. The hero's live clock
  is drawn by the site's Worker at `/api/clock/`; the demo ships two
  plain clock panels there (`assets/_root/api/clock/`), and both clock
  images carry `aria-hidden="true"` beside their empty `alt`. Phones
  (under 48em) no longer show the clock, which held Largest Contentful
  Paint at 2.7 s on Lighthouse CI's mobile profile.
- The "All N themes" return pill sits in the page flow after each theme
  demo instead of fixed to the bottom-left corner, where it covered a
  theme's own sticky or fixed content (Remit's section menu at
  1024x768). It is the last stop of the keyboard order.
- cipher: the home page sends 50885 bytes, 315 under the 50 KiB budget
  it had come within 4 bytes of. `main.js` loses `dockSearchButton()`
  and `styles.css` its `[data-ssg-search]` rule: ssg 0.0.77 puts its
  search button in the header slot at build time, so no built page has
  a slot left for either to act on.
- Passphrase: the header no longer shifts the page on load (CLS 0.028,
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
- Passphrase: without JavaScript the header links sat in one row beside
  the brand and ran past a 320px screen (WCAG 1.4.10); below 62rem they
  now take a row of their own and wrap.
- Profile: two or more buttons in a feature card wrap as a row
  with a 12px gap; on a phone they stacked with no space between them.
- Every theme with a `.section` rule (21 of them): the rule no longer
  reaches inside code blocks. The highlighter names brackets
  `punctuation section`, so each `(`, `)` and `{` took the section's
  vertical padding and its box covered the tokens on nearby lines.
  Nothing moved on screen, but axe could not measure the covered text
  and pa11y failed the Keystone documentation pages. The selector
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
- Remit: without JavaScript, below 64rem, the brand sits on the first
  row beside the search button and "Try it free". The open menu made the
  header 294px tall and the brand was centred on all of it, 125px below
  the two actions; the responsive audit reported the search trigger as
  `control-misaligned` at 768 and 820px. The actions now share a
  `.nav-actions` row, and the no-script header aligns to its first row.
- Remit: on the comparison layout below 48rem, the matrix becomes one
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
- Remit: on phones (up to 30rem) the home hero card overlaps the
  photo by its own 1.5rem padding instead of 3rem. At 320px the
  photo's lower edge ran through the wrapped eyebrow; the text sat on
  the solid card, but axe reported it as partly obscured.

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

## [0.0.4] - 2026-09-27

See [releases/v0.0.4.md](releases/v0.0.4.md).

## [0.0.3] - 2026-09-21

See [releases/v0.0.3.md](releases/v0.0.3.md).

## [0.0.2] - 2026-09-13

See [releases/v0.0.2.md](releases/v0.0.2.md).

## [0.0.1] - 2026-08-13

See [releases/v0.0.1.md](releases/v0.0.1.md).

[0.0.6]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.5...feat/v0.0.6
[0.0.5]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.4...v0.0.5
[0.0.4]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.3...v0.0.4
[0.0.3]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.2...v0.0.3
[0.0.2]: https://github.com/sebastienrousseau/ssg-themes.github.io/compare/v0.0.1...v0.0.2
[0.0.1]: https://github.com/sebastienrousseau/ssg-themes.github.io/releases/tag/v0.0.1
