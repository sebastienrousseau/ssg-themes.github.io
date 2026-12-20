# Changelog

## [1.0.0] - Unreleased

### Added

- An opt-in command-line layout (`nav_install_label`, `install_command`, `docs_nav`): a four-label header with a source link and an Install action, a home page led by tabbed install one-liners with copy buttons and real terminal output, a five-job bento grid, release, docs entry, requirements and FAQ bands, documentation pages with a grouped section menu, breadcrumbs (with `BreadcrumbList` JSON-LD), maintenance links and previous/next links, and Product, Docs, Community and Legal footer columns. Sites that set none of the keys render as before.
- Apple-scale type (17px body, 600-weight display sizes), a 1068px column shared by header, bands and footer, a translucent masthead inside `@supports` with an opaque default and a reduced-transparency override, and transform-only scroll reveals gated by `prefers-reduced-motion`.

- Optional `label_*` keys for every interface string and a `link_prefix` key for page links, each falling back to the English default, so the French pages show French navigation, footer, mode control and form labels and link to French pages.
- A site-tier product theme with twenty-one sample pages in English and their French translations.
- Every site name, link, form endpoint and piece of product copy read from front matter, so a site keeps its brand out of the layouts.
- A Display P3 block restating the accent and focus tokens with about a fifth more chroma at unchanged luminance, so the theme passes the gallery contrast gate.
- The gallery's three-state mode control (a 44px round button), and masthead links at least 44px wide (WCAG 2.5.5).

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded.
- The accent is the Bubble Tea violet family, with no cyan left: #4b2bbf (white on it, 8.8:1) on light grounds and #b69cff (deep ink on it, 8.5:1) on dark grounds and the masthead, for buttons, links, the Install action and the brand mark, in sRGB and Display P3. Pink stays for selection, green, amber and red for status.
- The beonux Fold wallpaper is the page ground in both modes (light Fold at 8%, dark Fold at 6%), off under reduced transparency, forced colours and print. The light status inks are a shade darker so every text pair keeps 7:1 over the wallpaper's darkest pixel.
- The accent and focus ring are green rather than rose, in sRGB and Display P3.

### Fixed

- From 64em to 80em the masthead links no longer run under the search button (37px overlap at 1024px on French pages).

