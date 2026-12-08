# Changelog

## [1.0.0] - Unreleased

### Added

- The password-generator.pro layouts as a site-tier theme, adapted from `jspassgen-site` at `cee0f05`: blue colour tokens gated at WCAG AAA (297 pairs, light and dark) with their Display P3 equivalents, a `<details>` language menu with the mode control's 44px shape, and a logo hero.
- Every label in the header, footer, home and 404 layouts is read from front matter, so one layout set serves English, German, Spanish and French; `content/` holds the site's two pages in all four locales and the 404 page.
- Every image (logo, favicon, Open Graph card) is served from cloudcdn.pro; the CSP meta tag allows `img-src 'self' data: https://cloudcdn.pro` and nothing else off-site.
