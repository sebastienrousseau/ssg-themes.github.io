---
title: "Lapis playground | Try a document query"
description: "Use the Lapis playground to try a small document and inspect the query result in the browser."
keywords: "documentation, playground"
layout: "doc"
language: "en"
translation_key: "playground"
date: "2026-12-08"
schema: "page"
changefreq: "monthly"
eyebrow: "Interactive"
headline: "Playground"
lead: "Check a document in your browser, with nothing uploaded."
prev_href: "/formats/"
prev_label: "Formats"
next_href: "/licence/"
next_label: "Licence"
toc_1: "Try it in your browser"
toc_1_id: "try"
toc_2: "Bring your own engine"
toc_2_id: "engine"
name: "Your Library"
short_name: "Your Library"
author: "Your Team"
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
og_image_alt: "Your Library documentation home page"
org_type: "Organization"
org_name: "Your Team"
org_url: "https://example.com/"
org_same_as_1: "https://example.com/source/"
org_same_as_2: ""
software_name: "Your Library"
software_description: "A small library that reads, edits and writes structured documents, with a query language, a command-line tool and a browser build."
software_language: "Rust"
software_platforms: "Linux, macOS, Windows, WebAssembly"
software_repo: "https://example.com/source/"
software_licence_url: "https://opensource.org/licenses/MIT"
software_version: "1.0.0"
app_name: "Your Library CLI"
app_path: "getting-started/"
app_os: "Linux, macOS, Windows"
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
label_llms_title: "Documentation index for AI agents"
llms_url: "/llms.txt"
nav_home: "Home"
nav_1_label: "Get started"
nav_1_url: "/getting-started/"
nav_2_label: "Playground"
nav_2_url: "/playground/"
nav_3_label: "Formats"
nav_3_url: "/formats/"
nav_4_label: ""
nav_4_url: ""
nav_cta_label: "Source"
nav_cta_url: "https://example.com/source/"
side_1_label: "Get started"
side_1_url: "/getting-started/"
side_2_label: "Formats"
side_2_url: "/formats/"
side_3_label: "Playground"
side_3_url: "/playground/"
foot_1_label: "Get started"
foot_1_url: "/getting-started/"
foot_2_label: "Formats"
foot_2_url: "/formats/"
foot_3_label: "Playground"
foot_3_url: "/playground/"
foot_4_label: "Licence"
foot_4_url: "/licence/"
footer_note: "A small library for structured documents, published under the MIT licence."
side_1_cur: ""
side_2_cur: ""
side_3_cur: " aria-current=\"page\""
---

Start with the sample and change one part of the query at a time. Compare the output after each change so you can see which field was selected.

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
<h3 class="step-title">Paste a document</h3>
</div>
<div class="playground-field">
<label for="playground-xml">Document source</label>
<textarea id="playground-xml" class="playground-textarea" spellcheck="false" rows="8">&lt;note&gt;
  &lt;to&gt;Ada&lt;/to&gt;
  &lt;body&gt;Hello&lt;/body&gt;
&lt;/note&gt;</textarea>
</div>
<div class="demo-toolbar">
<button type="button" id="btn-check" class="pill pill-primary">Check document</button>
<button type="button" id="btn-clear" class="pill pill-ghost">Clear</button>
</div>
</div>

<div class="demo-step">
<div class="step-head">
<span class="step-num" aria-hidden="true">2</span>
<h3 class="step-title">See the result</h3>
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

<h2 id="engine">Bring your own engine</h2>

This sample checks that a document is well-formed with a small scanner that reads it as text and never turns it into markup. A real site points the same markup at its own WebAssembly build, loaded only on this page so the rest of the site stays light.
