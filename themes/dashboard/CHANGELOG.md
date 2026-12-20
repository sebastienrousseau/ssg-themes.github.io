# Changelog

## Unreleased

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded.

- Rebuilt as an admin and operations dashboard: a sidebar grouped into
  Monitor, Configure and Help, a top bar with search, a sample-data badge
  and an account menu, and a breadcrumb and page head on every page.
- Added Findings, Servers and Settings pages in English and French, with
  sortable tables, a text and severity filter, an empty state, a detail
  drawer, 30-day check trackers, an error state and grouped settings rows
  with switches.
- Added KPI sparklines and deltas, two SVG charts with HTML axes and a data
  table, a bar list and an activity feed to the overview; the status ring
  now has five arcs.
- Added keyboard shortcuts with an off switch for single-key ones.
- Renamed the sample company to Belvedere throughout and marked every
  figure as sample data. Retuned the palette to calmer neutrals in light
  and dark.

## 1.0.0 - 2026-10-17

- Added the app shell: sidebar navigation that becomes a disclosed drawer
  below 64rem, and a top bar with search, language and colour mode.
- Added the status ring with agent and server lists either side, flows drawn
  in each entry's severity colour, and a legend that states each count.
- Added KPI tiles, a critical-finding banner, dashboard panels, severity
  pills and scrollable evidence tables, all filled from front matter and
  Markdown in English and French.
- Added a five-level severity palette held to WCAG AAA in light and dark.
