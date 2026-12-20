---
name: "Belvedere"
author: "SSG Theme Suite"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-dashboard"
theme_colour: "#3b2fb8"
brand_mark: "B"
base_path: "/dashboard/"
date: "2026-10-14"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
brand_tagline: "MCP estate · sample"
footer_note: "Belvedere is a fictional company. Every name, host and figure on these pages is sample data."
locale_path: "/dashboard/"
en_current: ' aria-current="true"'
fr_current: ""
label_skip: "Skip to main content"
label_home: "Belvedere overview"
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
crumb_root: "Belvedere · MCP estate"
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
title: "Workspace settings and access tokens | Belvedere"
description: "A sample settings page for the Belvedere workspace: grouped form rows, notification switches, an access token table and a danger zone."
keywords: "dashboard settings page, settings form, access tokens, admin theme"
crumb: "Settings"
headline: "Settings"
lead: "Grouped rows in the manner of macOS System Settings: one decision per row, explained in a line."
layout: "app"
translation_key: "settings"
current_settings: "true"
---
<div class="cc-settings cc-span-12">
<nav class="cc-subnav" aria-label="Settings sections"><ul><li><a href="#general">General</a></li><li><a href="#notifications">Notifications</a></li><li><a href="#tokens">Access tokens</a></li><li><a href="#danger">Danger zone</a></li></ul></nav>
<form class="cc-settings-form" action="https://example.com/your-form-endpoint" method="post">
<section class="cc-group" id="general" aria-labelledby="general-h"><h2 id="general-h">General</h2><p class="cc-group-note">How this workspace names itself and shows time.</p>
<div class="cc-rows">
<div class="cc-row"><label for="s-name">Workspace name</label><input id="s-name" name="workspace" type="text" value="Belvedere" autocomplete="organization"/></div>
<div class="cc-row"><label for="s-tz">Time zone</label><select id="s-tz" name="timezone"><option selected>UTC</option><option>Europe/London</option><option>Europe/Paris</option><option>America/New_York</option></select></div>
<div class="cc-row"><label for="s-range">Default date range</label><select id="s-range" name="range"><option>Last 7 days</option><option selected>Last 14 days</option><option>Last 30 days</option></select></div>
</div></section>
<section class="cc-group" id="notifications" aria-labelledby="notifications-h"><h2 id="notifications-h">Notifications</h2><p class="cc-group-note">Where alerts go. Critical findings always reach the on-call address.</p>
<div class="cc-rows">
<div class="cc-row"><label class="cc-switch" for="n-critical"><span class="cc-switch-text"><b>Critical findings</b><span>Email the on-call address as soon as one opens.</span></span><input class="cc-switch-input" type="checkbox" role="switch" id="n-critical" name="notify_critical" checked/><span class="cc-switch-track" aria-hidden="true"></span></label></div>
<div class="cc-row"><label class="cc-switch" for="n-stale"><span class="cc-switch-text"><b>Stale evidence</b><span>Warn when a server’s evidence passes 30 days.</span></span><input class="cc-switch-input" type="checkbox" role="switch" id="n-stale" name="notify_stale" checked/><span class="cc-switch-track" aria-hidden="true"></span></label></div>
<div class="cc-row"><label class="cc-switch" for="n-digest"><span class="cc-switch-text"><b>Weekly digest</b><span>A Monday summary of scores and open findings.</span></span><input class="cc-switch-input" type="checkbox" role="switch" id="n-digest" name="notify_digest"/><span class="cc-switch-track" aria-hidden="true"></span></label></div>
<div class="cc-row"><label for="s-oncall">On-call address</label><input id="s-oncall" name="oncall" type="email" value="oncall@example.com" autocomplete="email"/></div>
</div></section>
<section class="cc-group" id="tokens" aria-labelledby="tokens-h"><h2 id="tokens-h">Access tokens</h2><p class="cc-group-note">Tokens the nightly check uses to read each server. Sample values.</p>
<div class="cc-table" role="region" aria-labelledby="tokens-h" tabindex="0"><table class="cc-grid"><thead><tr><th scope="col">Name</th><th scope="col">Scope</th><th scope="col">Last used</th><th scope="col">Expires</th><th scope="col">Action</th></tr></thead><tbody><tr><td class="cc-mono">nightly-check</td><td>read</td><td>14 Oct 2026</td><td>31 Mar 2027</td><td><button class="button button-quiet" type="submit" name="revoke" value="nightly-check">Revoke<span class="visually-hidden"> nightly-check</span></button></td></tr><tr><td class="cc-mono">evidence-upload</td><td>write: evidence</td><td>14 Oct 2026</td><td>31 Jan 2027</td><td><button class="button button-quiet" type="submit" name="revoke" value="evidence-upload">Revoke<span class="visually-hidden"> evidence-upload</span></button></td></tr><tr><td class="cc-mono">ci-reader</td><td>read</td><td>2 Sep 2026</td><td>30 Nov 2026</td><td><button class="button button-quiet" type="submit" name="revoke" value="ci-reader">Revoke<span class="visually-hidden"> ci-reader</span></button></td></tr></tbody></table></div>
</section>
<section class="cc-group cc-group-danger" id="danger" aria-labelledby="danger-h"><h2 id="danger-h">Danger zone</h2>
<div class="cc-rows"><div class="cc-row cc-row-danger"><p>Deleting the workspace removes its evidence, scores and findings. It cannot be undone.</p><button class="button button-danger" type="submit" name="action" value="delete">Delete workspace</button></div></div>
</section>
<div class="cc-savebar"><p>Sample form: it sends nothing until you set form_action.</p><button class="button button-primary" type="submit" name="action" value="save">Save changes</button></div>
</form>
</div>
