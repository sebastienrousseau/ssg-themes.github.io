# Changelog

## [1.0.0] - Unreleased

### Software manual

- Opt-in reader tools, each behind a new front-matter key so a site that sets none of them renders as before: a primary top-bar action, a version menu, a source-code link, release facts, an install one-liner and a text terminal session on the home page, Diátaxis tiles and popular tasks, linked area cards; on guide pages an abstract, a version badge, View as Markdown and Copy page, copy buttons on code, See also, last updated, edit and report links, and arrow-key paging with a shortcut list.
- JSON-LD `dateModified` and `BreadcrumbList`; Markdown alternate and `llms.txt` links in the head; `tools/export_markdown.py` writes the Markdown copies, `llms.txt` and `llms-full.txt`.
- Type, widths and surfaces on the apple.com web scale; a translucent top bar with a solid default; print styles.
- The sample is now the manual for Sablo, a fictional command-line tool, organised as tutorials, how-to guides, concepts and reference.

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
