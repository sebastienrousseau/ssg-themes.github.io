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
title: "Made with Static Site Generator | Dashboard"
description: "How the Dashboard sample dashboard is built: Static Site Generator writes its charts, tables and drawer as plain HTML, and Skeletonic styles them."
keywords: "static site generator, skeletonic, static dashboard"
layout: "page"
translation_key: "made-with-ssg"
crumb: "Made with Static Site Generator"
headline: "How this dashboard is built"
lead: "This dashboard needs no server. Static Site Generator wrote every page to disk once, before you opened it."
---
## Static Site Generator builds the pages

[Static Site Generator](https://static-site-generator.com/) turns this theme's Markdown files and front matter into the pages you are reading. The source is [on GitHub](https://github.com/sebastienrousseau/static-site-generator).

The KPI tiles, the status ring, the charts and every table are plain HTML and inline SVG. So the overview loads with no database, no API call and no browser framework.

The generator also writes the search index behind the top bar and the French pages beside the English ones. It writes the sitemaps and each page's JSON-LD too.

## Skeletonic styles the theme

[Skeletonic](https://skeletonic.com/) is the CSS core under the theme's own stylesheet. It resets the browser defaults and supplies the base tokens. This dashboard sets its own values for the light and dark palettes, the 20px grid and the severity colours.

## What this means for the demo

- No cookies, analytics or third-party requests: a same-origin security policy blocks them.
- A small script runs sorting, filtering, the drawer and the shortcuts. Without it, the tables and finding cards still read in order.
- The gallery's gates check the colour tokens and the built pages against WCAG AAA on every commit.

Browse the other themes in the [SSG themes gallery](https://themes.static-site-generator.com/).
