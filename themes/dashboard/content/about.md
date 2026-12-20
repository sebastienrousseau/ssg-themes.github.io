---
name: "Dashboard"
author: "SSG Theme Suite"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-dashboard"
theme_colour: "#3b2fb8"
base_path: "/dashboard/"
date: "2026-10-14"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
brand_tagline: "MCP estate · sample"
footer_note: "Dashboard is a fictional company. Every name, host and figure on these pages is sample data."
locale_path: "/dashboard/"
en_current: ' aria-current="true"'
fr_current: ""
label_skip: "Skip to main content"
label_home: "Dashboard overview"
label_menu: "Menu"
label_nav: "Workspace"
label_langs: "Language"
label_theme: "Change colour theme"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_theme_system: "System"
label_search: "Search this workspace"
search_placeholder: "Search findings, servers…"
label_sample: "Sample data"
label_account: "Account"
account_name: "Sample operator"
account_email: "operator@example.com"
label_demo_content: "Sample data throughout."
label_footer_nav: "Workspace pages"
label_breadcrumb: "Breadcrumb"
slug_made_with: "made-with-static-site-generator"
foot_made_with: "Made with Static Site Generator"
crumb_root: "Dashboard · MCP estate"
nav_group_monitor: "Monitor"
nav_group_configure: "Configure"
nav_group_help: "Help"
nav_overview: "Overview"
nav_findings: "Findings"
nav_findings_count: "7"
nav_findings_count_label: "7 open"
nav_servers: "Servers"
nav_servers_count: "5"
nav_servers_count_label: "5 servers"
nav_settings: "Settings"
nav_about: "About this theme"
nav_contact: "Report an issue"
slug_findings: "findings"
slug_servers: "servers"
slug_settings: "settings"
slug_about: "about"
slug_contact: "contact"
snapshot_title: "Offline snapshot"
snapshot_time: "14 Oct 2026, 09:00 UTC"
snapshot_note: "A read-only capture. Nothing on these pages is live."
label_shortcuts: "Keyboard shortcuts"
keys_title: "Keyboard shortcuts"
keys_close: "Close"
keys_search: "Open search"
keys_focus: "Search from anywhere"
keys_go: "Go to Overview, Findings, Servers or Settings"
keys_rows: "Move between table rows"
keys_open: "Open the focused row"
keys_escape: "Close a drawer or dialog"
keys_help: "Show this list"
keys_toggle: "Single-key shortcuts"
keys_toggle_hint: "Turn off if they clash with your screen reader or speech input."
drawer_close: "Close details"
title: "About the Dashboard theme and its panels | Dashboard"
description: "What the Dashboard theme is for, the pages and panels it ships, how sample data gets in, and the keyboard and accessibility rules it keeps."
keywords: "dashboard theme, admin template, static dashboard, SSG theme"
layout: "page"
translation_key: "about"
current_about: "true"
crumb: "About this theme"
headline: "About the Dashboard theme"
lead: "Dashboard is an admin and operations theme you publish as static pages. It looks like an app console and reads like a report."
faq_title: "Questions about Dashboard"
faq_q1: "Is the data on these pages real?"
faq_a1: "No. It shows the MCP estate of a made-up company: three agents, five servers and two weeks of invented traffic. Replace it with your own before you publish."
faq_q2: "Where does a page get its figures?"
faq_a2: "From its own file at build time. Key figures and the status ring are front-matter fields; charts, tables and drawers are HTML in the Markdown body. There is no database and no client-side fetch."
faq_q3: "Does the dashboard update by itself?"
faq_a3: "No. It is a static site: rebuild it to show new figures. The settings form posts nowhere until you give it an endpoint."
faq_q4: "Does it work without JavaScript?"
faq_a4: "The pages, charts and tables do. Sorting, filtering and the drawer need JavaScript; without it the tables stay readable in their written order."
faq_q5: "Can I use it from the keyboard?"
faq_a5: "Yes. Press <kbd>?</kbd> on any page for the shortcuts. <kbd>/</kbd> searches, <kbd>G</kbd> then a letter changes page, and <kbd>Esc</kbd> closes the drawer."
---
## What Dashboard is for

Dashboard lays out a status, security or operations report the way a
product console does. A sidebar groups the pages into Monitor, Configure
and Help. A top bar holds search, the sample-data badge, language, colour
mode and the account menu.

Each page opens with its title and one line on the question it answers.
The panels follow in order of urgency.

## Sample data: a made-up MCP estate

The demo shows the MCP estate of Dashboard, a fictional company. It has
three agents, five servers on example domains and eight findings. It also
has two weeks of invented traffic.

Every figure is sample data. Replace it with your own before you publish.

## The four pages

- **Overview.** A critical alert and four key figures with sparklines come first. Then a status ring links the agents and servers. Two charts, the open findings, recent activity and calls by server follow.
- **Findings.** One table you can sort by any column and filter by text or severity. An empty state shows when nothing matches, and a drawer holds each finding's steps.
- **Servers.** A server table you can sort, with 30 days of nightly checks for each server. An error state marks the server whose evidence has stopped.
- **Settings.** Grouped form rows, switches, an access-token table and a danger zone.

## How data gets into a page

There is no database, and the browser fetches nothing. The build writes
each page once, from its own file.

- The overview's ring, lists and key figures are front-matter fields such as `server_1_name`, `server_1_sev` and `kpi_1_value`. A sparkline is an SVG path in `kpi_1_line` and `kpi_1_area`, drawn on a 100 by 32 grid.
- Charts, tables and drawers are HTML in the Markdown body.
- A table marked `data-cc-sortable` gets sort buttons. A `data-value` on a cell sets its sort key.
- A link marked `data-cc-drawer` opens the matching `article` in the drawer.
- Every chart has a text description. The calls chart also has a data table behind a disclosure.

## Panel states: loading, empty and error

A panel can be loading, empty or in error. The theme draws all three the
same way in both colour modes. Each has a title that says what happened,
and at most one next step.

<div class="cc-states">
<figure class="cc-state-demo"><div class="cc-state cc-state-loading" aria-busy="true"><p class="cc-state-title">Loading servers</p><span class="visually-hidden">Loading sample data.</span><span class="cc-skel" aria-hidden="true"></span><span class="cc-skel" aria-hidden="true"></span><span class="cc-skel cc-skel-short" aria-hidden="true"></span></div><figcaption>Loading</figcaption></figure>
<figure class="cc-state-demo"><div class="cc-state cc-state-empty"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 7h16v12H4zM4 7l3-3h10l3 3M9 12h6"/></svg><p class="cc-state-title">No evidence uploaded yet</p><p>Upload a capture from any server to score it.</p><a class="button button-secondary" href="../servers/">Open the servers page</a></div><figcaption>Empty</figcaption></figure>
<figure class="cc-state-demo"><div class="cc-state cc-state-error"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 3 2 20h20zM12 10v4M12 17v.5"/></svg><p class="cc-state-title">Could not read the snapshot</p><p>The file is missing or damaged. Rebuild the site from a fresh capture.</p><a class="button button-secondary" href="../contact/">Report the problem</a></div><figcaption>Error</figcaption></figure>
</div>

## Keyboard shortcuts

Press <kbd>?</kbd> on any page for the full list. <kbd>/</kbd> searches.
<kbd>G</kbd> then <kbd>O</kbd>, <kbd>F</kbd>, <kbd>S</kbd> or <kbd>T</kbd>
moves between pages. <kbd>J</kbd> and <kbd>K</kbd> move between table rows,
and <kbd>Esc</kbd> closes the drawer.

You can turn off single-key shortcuts in that same list. Your browser
remembers the choice.

## Colour and contrast

There are five severity levels: `critical`, `high`, `medium`, `low` and
`ok`. Each has a solid colour for dots, arcs and bars, and a tint and ink
pair for pills.

Every text pair clears 7:1 in light and dark. Every solid colour clears 3:1
against the surfaces it sits on. `scripts/contrast.py` checks both on every
commit. Each severity also appears as a word, so colour is never the only
signal.

## What Dashboard does not do

It is a static site, so nothing updates by itself. The settings form posts
nowhere until you give it an endpoint. Sorting and filtering need
JavaScript. Without it, the tables still read in their written order.
