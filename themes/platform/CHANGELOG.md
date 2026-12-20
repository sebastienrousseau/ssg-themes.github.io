# Changelog

## [1.0.0] - Unreleased

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded.

### Added

- A complete French site at `/fr/` (accueil, produit, kit-de-developpement, format-de-rapport, 404, fait-avec-static-site-generator), paired with the English pages by `translation_key` for hreflang, and the shared language selector in the header. Every interface string in the layouts (skip link, menu, mode control, family table, score and table labels, search widget labels) now comes from front matter.
- The layouts of a live company site as an anonymous site-tier theme: a company home page, a product page and documentation pages on one shell, one header and one footer, with every name, logo and link taken from front matter.
- Generic MIT sample content: a company home, a product page, an SDK guide, a report format page and a 404.
- The gallery's three-state mode control and a Display P3 block.
- Fixes the gallery gates asked for, which the live site adopts with the theme: the product palette's dark soft surface moves from `#272939` to `#252737` and its dark fail colour from `#ff8294` to `#ff98a6`, and the company palette's muted ink from `#4a5577` to `#404a69`, so every pairing reads at 7:1; card and table links are 44px targets; table headings are 12px; primary buttons are a flat fill with the second colour (darkened to 7:1) on hover, because axe cannot measure text on a gradient; and the header is opaque, because HTML_CodeSniffer cannot measure text on a translucent one.
