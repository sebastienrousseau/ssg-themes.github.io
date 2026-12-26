# Dashboard

Dashboard is an admin and operations dashboard theme for Static Site
Generator. It publishes a report as the shell of an app: a grouped sidebar
(Monitor, Configure, Help), a top bar with search, a sample-data badge,
language, colour mode and an account menu, and pages built from KPI tiles
with sparklines, SVG charts, a status ring, sortable and filterable tables,
a detail drawer, panel states and a settings form. Dark mode is a full
palette, not an inversion, and every page works from the keyboard.

![Dashboard screenshot](images/screenshot.png)

The demonstration is the MCP estate of Dashboard, a fictional company: three
agents, five servers on example domains, eight findings and two weeks of
invented traffic. Every figure is sample data. Replace all of it before you
publish.

## Build

From the repository root:

```sh
ssg build -f themes/dashboard/ssg.toml
```

## Pages and layouts

| Layout | Used by | What it renders |
| --- | --- | --- |
| `index` | `index.md` | Page head, critical alert, KPI tiles, status ring with flows, then the body as panels on a 12-column grid |
| `app` | `findings.md`, `servers.md`, `settings.md` | Page head, then the body as panels |
| `page` | `about.md`, `made-with-static-site-generator.md` | Page head and the body as prose in one panel |
| `contact` | `contact.md` | Page head, body and a contact form |
| `404` | `404.md` | Not-found state with a link back to the overview |

French pages sit in `content/fr/` with translated slugs (`constats`,
`serveurs`, `parametres`, `a-propos`, `fait-avec-static-site-generator`).
The footer credit links to the theme's own Made with Static Site Generator
page. `base.html` is the only document
shell and holds the drawer and shortcut dialogs; `header.html` emits the top
bar and the sidebar, `footer.html` the footer.

## Data

Every word on a page comes from its front matter or its body, so English and
French share one set of layouts.

- **Page head.** `crumb`, `headline`, `lead`, and on the overview
  `range_label`.
- **Ring.** `ring_value` and `ring_caption` sit in the centre. Each of the
  five arcs takes `ring_N_sev`, `ring_N_count`, `ring_N_label`, and its
  geometry on a 100-unit circle: `ring_N_dash` (length) and `ring_N_offset`
  (start).
- **Lists.** Three agents (`client_N_*`) and five servers (`server_N_*`,
  plus `server_N_score`). On wide screens `main.js` draws a flow from each
  entry to the ring in its severity colour; below 64rem the lists stack and
  the flows are not drawn.
- **KPI tiles.** `kpi_N_label`, `kpi_N_value`, `kpi_N_delta`, `kpi_N_note`,
  `kpi_N_sev`, and the sparkline paths `kpi_N_line` and `kpi_N_area` on a
  100 by 32 grid, for N = 1 to 4.
- **Panels.** HTML in the body. Wrap a panel in
  `<section class="cc-panel cc-span-8">` (`cc-span-4`, `5`, `7`, `8` or
  `12`), put tables in `<div class="cc-table" role="region" tabindex="0">`,
  and write a severity as `<span class="pill sev-high">High</span>`.
- **Charts.** An `svg.cc-svg` with `preserveAspectRatio="none"` beside
  HTML axis lists (`ul.cc-axis-y`, `ul.cc-axis-x`), so labels never scale.
  Give each chart an `aria-label` that states what it shows.
- **Tables.** `data-cc-sortable` on a table and `data-sort="text"` or
  `"num"` on a header cell add sort buttons; `data-value` on a cell sets its
  sort key. Write the button in the cell, as
  `<button class="cc-sort" type="button" disabled>`, and the table does not
  move when the script turns it on. A `.cc-toolbar` with `data-cc-toolbar="<table id>"` adds the
  text filter and severity chips, and a `[data-cc-empty]` state shows when
  nothing matches.
- **Drawer.** A link with `data-cc-drawer` and `href="#id"` opens a copy of
  the `article` with that id in the drawer; without JavaScript it jumps to
  the article on the page.
- **States.** `.cc-state` with `cc-state-loading`, `cc-state-empty` or
  `cc-state-error`.

Severity classes are `sev-critical`, `sev-high`, `sev-medium`, `sev-low` and
`sev-ok`. Each sets a solid colour (dots, arcs, bars, flows) and a tint and
ink pair (pills); the words always appear beside the colour.

## Keyboard

`?` lists the shortcuts. `/` focuses search, `G` then `O`, `F`, `S` or `T`
moves between pages, `J` and `K` move between table rows, and `Esc` closes
the drawer. Single-key shortcuts can be turned off from that list (WCAG
2.1.4); they never fire while a field or a dialog has focus.

## Search

The header search field hands its query to the search dialog SSG injects, so
there is one index and one result list, and takes the place of the
generator's floating search button (`main.js` detaches it; Cmd+K and Ctrl+K
still open the dialog). The field stays hidden when that dialog is absent
or JavaScript is off.

## Accessibility and resilience

- WCAG 2.2 AAA colour-token targets in light and dark schemes, including
  every severity pair
- 44-by-44-pixel controls and visible keyboard focus
- tables in labelled, keyboard-scrollable regions
- reduced-motion, forced-colour, print, no-JavaScript and no-CSS fallbacks
- same-origin content security policy and no third-party requests

Automated checks are evidence for the tested pages and environments, not a
permanent certification. Re-run the repository gates after changing content or
colours.

## Security

Every page carries one Content Security Policy, declared in
`_layouts/base.html` and identical across all themes in this suite:

```
default-src 'self'; base-uri 'none'; object-src 'none';
script-src 'self'; style-src 'self'; img-src 'self' data:;
font-src 'self'; connect-src 'self'; manifest-src 'self';
form-action 'self' {form_origin}
```

No inline script or inline style is used: the ring's arcs, the charts and
the sparklines are SVG presentation attributes, and the flows are drawn
with DOM calls from `main.js`. Nothing loads from a third-party origin.

The contact page's form posts to `form_action`, and `form_origin` is the
origin the policy allows it to post to. The settings form's `action` is
written in `settings.md` and `fr/parametres.md`. All of them default to
placeholders on `https://example.com`. Point them at your own endpoint
before you deploy, or the browser blocks the POST.

## Credits

The visual language (sidebar shell, status ring with flows, severity palette)
follows the dashboard of passmcp-graph v0.0.7. This theme is a separate
implementation on the Skeletonic Stylus 3.0.0 core; no markup is shared.

## Licence

MIT.
