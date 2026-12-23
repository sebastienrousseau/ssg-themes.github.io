# Changelog

## [1.0.0] - Unreleased

### Changed

- Two languages, English and French. Every page has a French counterpart under `content/fr/` with a translated slug, French front matter, structured data and alt text, and the header, footer, contact form, sandbox and page scripts render in French on French pages. The German, Spanish, Italian and Dutch stub pages and the languages page are removed; their URLs redirect to the English home.
- Form controls and the generator's search button take the system stack (`font-family: inherit`).
- Crisp institutional palette: `#111214` charcoal ink, `#99000c` deep crimson, `#db0011` signal red, `#ffffff` pure white, `#f2f3f5` cool platinum stone and `#101318` obsidian bands, in light and dark at WCAG 2.2 AAA, with Display P3 reds where the screen can show them.
- Skeletonic's system font stack replaces Inter and JetBrains Mono; the font files, their preloads and `@font-face` rules are removed.
- The information architecture of an institutional financial network: a utility bar for audiences and service status; full-width grouped panels; a statement hero on the ink with a photograph behind the tracker; a path per audience; service status and cut-offs; news beside events; heroes of section fronts and reading pages on the ink; a dense footer on the ink with a service-status link. Security moves from the main menu to the utility bar, the Developers panel and the footer.
- Redesigned as a payments-infrastructure site: Solutions, Network, Standards, Developers, Security, Insights and About; a payment tracker drawn in HTML as the hero; sample-labelled figures; the ISO 20022 message flow and regulatory timeline; a developer band with a request and response; regional reach with currencies and cut-offs; security evidence; insights; and a contact route per audience. New `hub` layout for section fronts; the comparison and evidence layouts are retired (their pages use `page` and `hub`).
- One proportion, phi, for spacing, type, widths and splits; the PRISM stylesheet and `payments-prism.css` are replaced by one `styles.css`.
- Icons are beonux web glyphs.

### Fixed

- The sandbox scripts resolve the runtime, samples and service worker from their own address, so the page works under a sub-path; they say plainly when a site ships no runtime instead of reporting a connection error, and request a service worker or corpus manifest only when the page names one.

### Added

- A site-tier payments product theme on PRISM: home, content, browser demo, comparison, evidence, contact and not-found layouts, with neutral sample pages for every page the header and footer link to.
- The Contents rail and heading anchors on long pages, built by `payments-prism.js`.

### Changed

- Every brand value (product name, site address, social card, favicon, form endpoint, CSP origins, analytics, product links, footer lines) is read from front matter, so the layouts carry no site's brand. The README lists the keys.

### Fixed

- Tick marks drawn as SVG, the run-panel glow kept off the notes below it, the demo's select chevrons drawn with borders, and room kept for the figures' reveal, so axe can measure the contrast of every text run.
