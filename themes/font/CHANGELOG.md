# Changelog

## [1.0.0] - Unreleased

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded. The specimen sample lines still read `--font-specimen`, so a foundry can show its own face; the gallery leaves it unset.

### Added

- Specimen: a typeface specimen site with a navy hero, one row per weight and style of the family (the Semibold rows behind `has_semibold`), a prose page and a 404, on blue light and dark tokens gated at WCAG AAA, with the Display P3 block restating the same colours.
- `lang` and `dir` come from front matter, so the same layouts serve a left-to-right page and a right-to-left one; every label the chrome prints is a front-matter field.
- Anonymous layouts: the site name, logo, links, typeface facts, font stylesheets, CSP image host and copyright holder are front matter, and the family on show is the `--font-specimen` custom property.
- The header carries the generator's search slot, so the search button sits beside the mode control instead of over it.
- Sample content for a generic typeface at example.com, MIT-licensed like the layouts, with no font files.
