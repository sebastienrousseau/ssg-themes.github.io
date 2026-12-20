# Changelog

## [1.0.0] - Unreleased

### Changed

- Redesigned as a music artist theme for DJs, producers, bands and labels: a dark stage home with the latest release, a track-list sample player, tour dates, discography, biography, press kit, booking form and newsletter; new pages music, tour and press; the software pages redirect to the nearest artist page.
- A rebuilt top bar that never overlaps from 320 to 1920 px: below 60em the links open as a keyboard-operable sheet, and without JavaScript they show as a row.
- The Skeletonic system font stack only, a golden-ratio scale, and photos from the CloudCDN stocks.

### Removed

- The vendored Sine Wave Generator build, its analyser and the live visuals.

### Added

- Optional `label_*` keys for every interface string and a `link_prefix` key for page links, each falling back to the English default, so the French pages show French navigation, footer, mode control and form labels and link to French pages.
- A site-tier product theme with sixteen sample pages in English and their French translations.
- Every site name, link, form endpoint and piece of product copy read from front matter, so a site keeps its brand out of the layouts.
- A Display P3 block restating the accent and focus tokens with about a fifth more chroma at unchanged luminance, so the theme passes the gallery contrast gate.
- The gallery's three-state mode control (a 44px round button), and masthead links at least 44px wide (WCAG 2.5.5).
