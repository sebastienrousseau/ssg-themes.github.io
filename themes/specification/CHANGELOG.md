# Changelog

## [1.0.0] - Unreleased

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded.

### Added

- A complete French site under `/fr/` with translated slugs, hreflang pairs (en-GB, fr, x-default), the shared language selector in the header, and every interface string (skip link, menu, mode control, breadcrumb, table regions, search dialog) read from front matter.
- Metadata: a documentation site for a developer library, with a hero home page and code terminal, guide and reference pages, a filterable FAQ, a contact form, an offline page and a 404.
- Anonymous layouts: the site name, logo, icons, navigation, footer links, copyright holder, CSP origins and software facts are front matter, and internal links use `{{site_path}}`.
- Sample content for a generic library at example.com, MIT-licensed like the layouts.

### Accessibility

- The mode control's accessible name includes its state ("Colour theme: System / Light / Dark"), restored on reload.
- Code blocks and terminals wrap instead of scrolling, and the terminal grid stacks below 64rem, so pages reflow at 320 px.
- The code-block window bar is a border rather than a pseudo-element overlay, so contrast tools can measure the code.
- Breadcrumb links, FAQ filter pills and FAQ buttons are 44 px targets; the filter is a group of pressed-state buttons.
- The breadcrumb separator, FAQ counts and button-styled links in prose meet AAA contrast in every mode.
