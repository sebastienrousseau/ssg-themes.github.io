# Changelog: IDE

All notable changes to this theme. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded.
- Rebuilt as a product site for an AI code editor: Product, Docs, Pricing
  and Changelog navigation with one Download action, an HTML editor
  product shot, Plan to Ship workflow bands, models and privacy,
  integrations, pricing, downloads with requirements, a release band, an
  FAQ and a closing call to action.
- The sample product is now Ondine, a fictional AI code editor, in
  place of the theme's old name; links to real repositories and sites
  were replaced with `example.com` addresses.

### Added

- Docs and Changelog pages in English and French, with breadcrumbs and
  `BreadcrumbList` structured data.
- Copy buttons for install commands, added by script so readers without
  JavaScript never meet a dead control.

### Removed

- The abstract light-trail hero photograph and the terminal grid preview.

## [0.0.1] — 2026-08-29

Initial release of the theme (then named Voxt) for Static Site Generator (SSG).

### Added

- Single-page developer and AI tools showcase layout with high-contrast IDE dock preview.
- Dynamic dark/light mode switching with CSS custom properties and instant storage caching.
- Zero-trust security model: strict CSP, zero external CDN scripts, subresource integrity.
- Typed frontmatter validation schema (`content.schema.toml`).
- Responsive layouts tested down to 320px viewport widths with WCAG AAA contrast tokens.
