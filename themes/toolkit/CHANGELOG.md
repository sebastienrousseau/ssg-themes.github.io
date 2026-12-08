# Changelog

## [1.0.0] - Unreleased

### Added

- A site-tier theme for utility-library documentation, adapted from Passkey: rust-orange accent tokens gated at WCAG AAA (light and dark), a `<details>` language menu with the mode control's 44px shape, a hero with an optional image and a row of six modules.
- Every label in the header, footer, home and 404 layouts is read from front matter, so one layout set serves English, German, Spanish and French; `content/` holds a sample library's four pages in all four locales and the 404 page.

### Changed

- Anonymous: the layouts carry no site, product or person. The wordmark, logo, favicon, social image, JSON-LD facts, module names, project links and copyright line are front-matter keys (see README.md), and the sample content describes a neutral "Your Library" under MIT.
