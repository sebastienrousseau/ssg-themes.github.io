# Changelog

## [1.0.0] - Unreleased

### Added

- Manual: a multi-page technical guide, from the production layouts of a live installation guide. A hero home page with up to nine feature cards and an optional banner, guide pages with a grouped section sidebar, breadcrumbs, an in-page contents list and a pager, tip, warning and danger callouts, prose pages and a 404.
- Anonymous layouts: the site name, logo, icons, Open Graph image, top-bar and footer links, the sidebar, the CSP image origin and the copyright holder are front matter.
- Sample content for a generic laptop-installation guide at example.com, MIT like the layouts.

### Accessibility

- AAA contrast in light, dark and system modes, with a Display P3 accent held to the same thresholds.
- The mode control's accessible name includes its state ("Colour theme: System / Light / Dark").
- Every navigation link, breadcrumb, pager link and button is a 44 px target; card and pager grids reflow at 320 px.
- Code blocks wrap rather than scroll on narrow screens; paragraphs are spaced at 2.5 times the line height.
- The generator's search shortcut hint is hidden, so the button's visible text matches its name.
