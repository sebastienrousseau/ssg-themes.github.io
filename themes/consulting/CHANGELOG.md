# Changelog

## [Unreleased]

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded. Atkinson Hyperlegible, its four WOFF2 files and preloads are gone.
- Redesigned the demo as an independent consultant's site: an audience-and-outcome hero, fixed-scope services, a proof band drawn from a sample deliverable, a four-step engagement process, an about strip, an FAQ and one booking path. The Services, Approach and About pages replace Projects, Research and Studio.
- Apple-style type and widths: 48/40px display sizes at 600 weight, 1068px bands, a 734px reading measure on the header's left edge, 20px bento gaps and 28px tiles; a translucent masthead inside `@supports` with an opaque default and a reduced-transparency override; transform-only scroll reveals gated by reduced motion.

### Added

- Optional `nav_cta_label`, `cta_primary_slug`, `cta_secondary_slug`, `hero_note` and `breadcrumb_name` front-matter keys, each falling back to the previous output.

## [1.0.0] - 2026-12-10

### Added

- Initial release of the anonymous Counsel site-tier portfolio and research publication theme in English and French, gated at WCAG 2.2 AAA in light and dark modes.
