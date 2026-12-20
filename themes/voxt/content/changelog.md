---
layout: "page"
title: "Release notes and changelog | Voxt"
description: "Every release of Voxt, the sample AI code editor, newest first: what was added, changed and fixed, with ISO dates in Keep a Changelog format."
keywords: "voxt changelog, release notes, ai code editor updates"
date: "2026-12-12"
translation_key: "changelog"
breadcrumb_name: "Changelog"
headline: "Changelog"
lead: "Every Voxt release, newest first. The format follows Keep a Changelog."
form_origin: "https://example.com"
author: "SSG Theme Suite"
name: "Voxt"
language: "en-GB"
app_version: "2.4.0"
app_category: "AI code editor"
app_summary: "Voxt is a fictional AI code editor for macOS, Windows and Linux that plans, edits and tests code with you. Sample content for the IDE theme."
price_currency: "GBP"
logo_alt: "Voxt logo"
lang_code: "EN"
lang_change: "Change language"
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
locale_path: "/voxt/"
base_path: "/voxt/"
en_current: " aria-current=\"true\""
fr_current: ""
slug_docs: "docs"
slug_changelog: "changelog"
label_home: "Voxt home"
label_menu: "Menu"
label_menu_toggle: "Toggle navigation menu"
label_nav: "Main navigation"
label_langs: "Language"
label_skip: "Skip to main content"
label_breadcrumb: "Breadcrumb"
nav_product: "Product"
nav_docs: "Docs"
nav_pricing: "Pricing"
nav_changelog: "Changelog"
cta_download: "Download"
cta_docs: "Read the docs"
label_col_product: "Product"
label_col_resources: "Resources"
label_col_legal: "Legal"
link_models: "Choosing a model"
link_shortcuts: "Keyboard shortcuts"
link_faq: "Questions and answers"
link_privacy: "Privacy"
link_security: "Data and security"
link_licence: "Theme licence (MIT)"
footer_desc: "An AI code editor for macOS, Windows and Linux that plans, edits and tests with you."
footer_note: "Voxt is a fictional product shown by the IDE theme. Its prices, versions, downloads and policies are sample content."
label_built_with: "Built with"
label_and: "and"
---

<p>Dates are ISO 8601. Versions follow <a href="https://semver.org/">Semantic Versioning</a> and the layout follows <a href="https://keepachangelog.com/en/1.1.0/">Keep a Changelog</a>.</p>

<h2 id="v2-4-0">2.4.0 (2026-12-12)</h2>

<h3>Added</h3>
<ul>
<li>Parallel agents: run up to four at once, each in its own Git worktree.</li>
<li>Plans list the files each step will touch before you approve them.</li>
</ul>

<h3>Changed</h3>
<ul>
<li>Test output streams into the agent panel instead of arriving at the end.</li>
</ul>

<h3>Fixed</h3>
<ul>
<li>Rejecting the last hunk in a file no longer leaves the file marked as changed.</li>
</ul>

<h2 id="v2-3-1">2.3.1 (2026-11-20)</h2>

<h3>Fixed</h3>
<ul>
<li>Completions no longer stall after the project index is rebuilt.</li>
<li>The Windows installer keeps your settings when upgrading.</li>
</ul>

<h2 id="v2-3-0">2.3.0 (2026-10-30)</h2>

<h3>Added</h3>
<ul>
<li>Model Context Protocol servers can be added per project.</li>
<li>Settings import from VS Code on first launch.</li>
</ul>

<h3>Changed</h3>
<ul>
<li>Each job (plan, write, review) can now use a different model.</li>
</ul>
