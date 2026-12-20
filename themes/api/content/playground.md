---
title: "Try Smalt fault checks in your browser | Smalt"
description: "Paste markup into the Smalt playground to see the fault code, line and column the API would report, checked in the page with no request sent."
keywords: "smalt playground, markup checker, browser, fault codes"
layout: "doc"
language: "en"
translation_key: "playground"
date: "2026-12-20"
schema: "page"
changefreq: "monthly"
eyebrow: "Guides"
headline: "Playground"
lead: "The API's fault codes and positions, computed in this page before you spend a request."
prev_href: "/errors/"
prev_label: "Errors and rate limits"
next_href: "/formats/"
next_label: "Concepts"
toc_1: "Try it in your browser"
toc_1_id: "try"
toc_2: "Connect your own checker"
toc_2_id: "engine"
crumb_ld: "true"
crumb_home_path: ""
crumb_parent_label: "Guides"
crumb_parent_url: "/guides/"
crumb_parent_path: "guides/"
edit_url: "https://example.com/source/edit/main/docs/playground.md"
name: "Smalt"
short_name: "Smalt"
author: "Smalt maintainers"
lang_code: "EN"
lang_change: "Change language"
locale_path: "/"
base_path: "/"
copyright_year: "2026"
img_origin: ""
form_origin: ""
favicon: ""
logo: "/assets/logo.svg"
og_image: ""
og_image_width: ""
og_image_height: ""
og_image_local: "images/screenshot.png"
og_image_alt: "API theme home page: a navy banner with a first request in cURL and its JSON response"
org_type: "Organization"
org_name: "Smalt maintainers"
org_url: "https://example.com/"
org_same_as_1: "https://example.com/source/"
org_same_as_2: ""
software_name: "Smalt Python SDK"
software_description: "The client library for Smalt, a fictional sample HTTP API that checks markup documents and returns each fault with its line, column and a stable code."
software_language: "Python"
software_platforms: "Python 3.10+"
software_repo: "https://example.com/source/"
software_licence_url: "https://opensource.org/licenses/MIT"
software_version: "1.4.0"
app_name: ""
app_path: ""
app_os: ""
lang_1_label: "English"
lang_1_code: "en"
lang_1_url: "/"
lang_1_current: " aria-current=\"true\""
lang_2_label: "Français"
lang_2_code: "fr"
lang_2_url: "/fr/"
lang_2_current: ""
label_skip: "Skip to main content"
label_menu: "Menu"
label_nav: "Main"
label_langs: "Language"
label_theme: "Colour theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_docs: "Documentation"
label_footer_nav: "Documentation"
label_docs_nav: "Documentation sections"
label_crumbs: "Breadcrumb"
label_pager: "Page"
label_prev: "Previous"
label_next: "Next"
label_toc: "On this page"
label_copy_md: "Copy Markdown"
label_copy_md_title: "Copy this page as Markdown"
label_copied: "Copied"
label_copy_code: "Copy"
label_updated: "Last updated"
label_edit: "Edit this page"
label_report: "Report a problem"
report_url: "https://example.com/source/issues/new"
doc_badge_label: "API version"
doc_badge: "2026-11-01"
label_llms_title: "Documentation index for AI agents"
llms_url: "/llms.txt"
nav_home: "Home"
nav_1_label: "Get started"
nav_1_url: "/getting-started/"
nav_1_cur: ""
nav_2_label: "Guides"
nav_2_url: "/guides/"
nav_2_cur: " aria-current=\"page\""
nav_3_label: "Concepts"
nav_3_url: "/formats/"
nav_3_cur: ""
nav_4_label: "Reference"
nav_4_url: "/reference/"
nav_4_cur: ""
nav_5_label: "Changelog"
nav_5_url: "/changelog/"
nav_5_cur: ""
nav_cta_label: "Get an API key"
nav_cta_url: "/getting-started/#key"
side_1_label: "Quickstart"
side_1_url: "/getting-started/"
side_1_cur: ""
side_2_label: "Guides"
side_2_url: "/guides/"
side_2_cur: ""
side_3_label: "Authentication"
side_3_url: "/authentication/"
side_3_cur: ""
side_4_label: "Errors and rate limits"
side_4_url: "/errors/"
side_4_cur: ""
side_5_label: "Playground"
side_5_url: "/playground/"
side_5_cur: " aria-current=\"page\""
side_6_label: "Concepts"
side_6_url: "/formats/"
side_6_cur: ""
side_7_label: "API reference"
side_7_url: "/reference/"
side_7_cur: ""
side_8_label: "Changelog"
side_8_url: "/changelog/"
side_8_cur: ""
side_9_label: "Status"
side_9_url: "/status/"
side_9_cur: ""
foot_1_label: "Quickstart"
foot_1_url: "/getting-started/"
foot_2_label: "Guides"
foot_2_url: "/guides/"
foot_3_label: "Concepts"
foot_3_url: "/formats/"
foot_4_label: "API reference"
foot_4_url: "/reference/"
foot_5_label: "Changelog"
foot_5_url: "/changelog/"
fc2_h: "Resources"
fc2_1_label: "Status"
fc2_1_url: "/status/"
fc2_2_label: "Playground"
fc2_2_url: "/playground/"
fc2_3_label: "Errors and rate limits"
fc2_3_url: "/errors/"
fc3_h: "Legal"
fc3_1_label: "Licence"
fc3_1_url: "/licence/"
fc3_2_label: "Security policy"
fc3_2_url: "/.well-known/security.txt"
footer_note: "Smalt is a fictional HTTP API that demonstrates this theme: no request on these pages reaches a real service. The sample content is published under the MIT licence."
---

Start from the sample, then break it on purpose: delete a closing tag or repeat an attribute, and check again to see the fault and where it sits.

<div class="playground-box" id="doc-playground">
<div class="playground-header">
<div>
<h2 class="playground-title" id="try">Try it in your browser</h2>
<p class="field-hint">Runs in this page. Nothing you type leaves your device.</p>
</div>
<span id="playground-status" class="status-tag" role="status">Ready</span>
</div>

<div class="demo-step">
<div class="step-head">
<span class="step-num" aria-hidden="true">1</span>
<h3 class="step-title">Paste the markup to check</h3>
</div>
<div class="playground-field">
<label for="playground-xml">Markup to check</label>
<textarea id="playground-xml" class="playground-textarea" spellcheck="false" rows="8">&lt;item&gt;
  &lt;title&gt;Release 1.0&lt;/title&gt;
  &lt;link&gt;https://example.com/&lt;/link&gt;
&lt;/item&gt;</textarea>
</div>
<div class="demo-toolbar">
<button type="button" id="btn-check" class="pill pill-primary">Check document</button>
<button type="button" id="btn-clear" class="pill pill-ghost">Clear</button>
</div>
</div>

<div class="demo-step">
<div class="step-head">
<span class="step-num" aria-hidden="true">2</span>
<h3 class="step-title">Read the report</h3>
</div>
<div class="playground-stats" role="group" aria-label="Document statistics">
<div class="stat-pill">
<span class="stat-label">Root element</span>
<span id="stat-root" class="stat-val">—</span>
</div>
<div class="stat-pill">
<span class="stat-label">Elements</span>
<span id="stat-nodes" class="stat-val">—</span>
</div>
</div>
<pre id="output-view" class="output-view" tabindex="0" role="region" aria-live="polite" aria-label="Result">Press Check document to see the result.</pre>
</div>
</div>

<script type="module" src="/assets/playground.js"></script>

<h2 id="engine">Connect your own checker</h2>

The checker on this page is a small scanner that reads the input as text and never turns it into markup, so nothing you paste can run. A site built on this theme swaps it for its own engine, such as a WebAssembly build of its library, loaded on this page alone so the rest of the site stays light.
