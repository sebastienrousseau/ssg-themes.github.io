# Changelog

## [1.0.0] - Unreleased

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded.

### Added

- Almanac: a site-tier theme for a daily-content archive, from the production layouts of a live site, with eleven anonymous English sample pages (MIT).
- One shell (`base.html`) with header and footer partials that every layout extends, and the CSP and photograph rule as partials.
- The gallery's three-state colour mode control (`theme-init.js`, `main.js`) and design-token vocabulary, with light, dark and Display P3 tokens gated at WCAG AAA (text 7:1, UI 3:1).
- Text never sits on the photograph: the top bar, the entry card and the footer are opaque.
- Every brand string (name, icons, links, photograph, image host, copyright holder) comes from front matter; the layouts name no site.
