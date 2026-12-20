# Changelog

## [1.0.0] - Unreleased

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded. Inter and JetBrains Mono, their four WOFF2 files and the preload are gone.

### Added

- A French edition of every page under `/fr/`, with translated slugs, `en-GB`/`fr-FR`/`x-default` alternates and the shared language selector in the header. Every label in the layouts and every string in the sample workspace and playground apps now comes from front matter, with numbers and lists formatted for the page's language.
- A site-tier theme for an in-browser app and validator on the PRISM
  design: a mega-menu shell, a product home page with a notice band, a
  three-column workspace, a tabbed playground, a notice page with a
  countdown, a contact form, content pages and a 404, with English
  sample pages and images served only from cloudcdn.pro.
- Every site-specific value (name, origin, images, form host, the
  Developers panel, the footer columns and assurance lines, the legal
  line and each page's app copy) is read from page front matter, and the
  workspace and playground load the scripts the page names, so a site
  keeps its brand and its app outside the theme; see README.md.
- A small MIT sample app (`assets/_root/app/`) so the workspace and the
  playground answer out of the box.
