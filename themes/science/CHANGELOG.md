# Changelog

## [1.0.0] - Unreleased

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded. MathML keeps the browser's own math font.

### Added

- A research-library design: paper and ink tokens with one teal accent, serif display type, 1068px bands, a translucent masthead with an opaque default, and home sections for a captioned SVG figure with install tabs, notebook cells, MathML methods, a sample-labelled benchmark table, reproducibility facts, examples and a BibTeX block with a copy button. Each prints only when its keys are set, and `nav_science` opts into the research header and footer; see the README.
- `methods/`, `examples/` and `cite/` sample pages in English and French. The sample library is now Varilo.
- Optional `label_*` keys for every interface string and a `link_prefix` key for page links, each falling back to the English default, so the French pages show French navigation, footer, mode control and form labels and link to French pages.
- The Entropy layouts as a site-tier theme, with seventeen sample pages in English and their French translations.
- Front-matter keys for every brand value the layouts print (name, logo, links, publisher, copyright, form endpoint, menu and home page copy), listed in the README.
- A Display P3 block restating the accent and focus tokens with more chroma at unchanged luminance, so the theme passes the gallery contrast gate.
- A three-state mode control (a 44px round button), and masthead links at least 44px wide (WCAG 2.5.5).
