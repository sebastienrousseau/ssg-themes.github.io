# Changelog

## [1.0.0] - Unreleased

### Added

- API product site: the sample is now Smalt, a fictional HTTP API. The home banner shows a first request in cURL and Python with a copy button and its JSON response; then a three-step quickstart, a bento of production features, an endpoint list with method badges, errors and rate limits, a release and status band and a closing call to action. New pages: guides, authentication, errors and rate limits, API reference, changelog and status, in English and French.
- Optional layout keys, each drawn only when set: a fifth header link and current-page markers, two footer columns, a release pill, the request console, quickstart steps, card tag chips, the endpoint list, the release and status band, a closing section, a parent crumb and a `BreadcrumbList` node, a version badge, code copy buttons, a last-updated row with edit and report links, and contents links five to eight.
- A two-column endpoint reference for any page whose body holds `.endpoint` sections.

### Changed

- apple.com proportions: 1068 px bands and 734 px reading width, display type at 32 to 48 px weight 600, a 20 px bento gap with 28 px tiles and no card shadows, an opaque top bar made translucent only inside `@supports`, and transform-only scroll reveals.

### Removed

- The wave artwork (`assets/hero.svg`); the request console replaces it.
- The sample logo (`assets/logo.svg`): with `logo` empty the header draws the theme's beonux mark inline and the favicon is `assets/marks/api-favicon.svg`, copies of the CloudCDN masters.

- Lapis: the Document theme's layouts and front matter contract in a new face, in Luminous Blue (WGSN x Coloro Colour of the Year 2027, Coloro 125-28-38, read as `#13427c`). A top bar with centred links, a call-to-action pill and a language menu; a navy home banner with artwork on its right half; code tabs drawn as a terminal window; feature cards and large facts; a navy page band over prose, documentation and 404 pages.
- The banner, page bands and terminal are navy in both schemes, with their own `--hero-*` tokens held at AAA by the contrast gate.
- The brand mark is the `logo` image from front matter, so the layouts draw no site's mark.
- Sample content for a generic library at example.com in English and French, MIT-licensed like the layouts, with a sample logo and wave artwork drawn as SVG.
