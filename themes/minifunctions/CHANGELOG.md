# Changelog

## [1.0.0] - Unreleased

### Added

- The minifunctions.com layouts as a site-tier theme, adapted from `password-generator` (itself from `jspassgen-site` at `cee0f05`): rust-orange accent tokens gated at WCAG AAA (297 pairs, light and dark), a `<details>` language menu with the mode control's 44px shape, a logo hero and a row of the six crates the library re-exports.
- Every label in the header, footer, home and 404 layouts is read from front matter, so one layout set serves English, German, Spanish and French; `content/` holds the site's four pages in all four locales and the 404 page.
- Every image (logo, favicon, Open Graph card) is served from cloudcdn.pro; the CSP meta tag allows `img-src 'self' data: https://cloudcdn.pro` and nothing else off-site.
