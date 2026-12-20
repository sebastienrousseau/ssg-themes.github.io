---
title: "AI: a documentation theme for AI products, with search"
description: "Sylvane is a versatile environment for learning and answers, with searchable documentation, responsive guides and an optional AI endpoint."
keywords: "AI, AI documentation theme, documentation search, static site generator"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "index"
language: "en-GB"
locale: "en_GB"
name: "Sylvane"
category: "welcome"
alternate_home: "true"
alternate_fr: "fr/"
translation_key: "home"
hero_lead: "Bring your documentation to life with searchable guides, a helpful FAQ and an optional connection to your own assistant service."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
brand_mark: "A"
brand_logo: "/sylvane-mark.svg"
brand_strong: "Sylvane"
brand_rest: ""
title_suffix: " · Sylvane"
theme_color: "#343bb4"
fonts_css: ""
img_origin: ""
media_origin: ""
favicon_ico: "/favicon.ico"
favicon_svg: ""
apple_touch_icon: ""
og_image: ""
org_name: "SSG Theme Suite"
org_url: "https://themes.static-site-generator.com/"
search_index: "/search.json"
qa_index: "/qa.json"
sw_url: ""
jsonld_kind: ""
top_1_label: "Source"
top_1_url: "https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/ai"
ver_current: "v0.0.1"
copyright: "Released under the MIT licence."
sidebar: "<details> <summary>Getting started</summary> <ul><li><a href=\"/\">Overview</a></li><li><a href=\"/getting-started/\">Getting started</a></li></ul> </details> <details> <summary>Reference</summary> <ul><li><a href=\"/configuration/\">Configuration</a></li></ul> </details> <details> <summary>Help</summary> <ul><li><a href=\"/faq/\">Questions and answers</a></li></ul> </details>"
home_url: "/"
lang_code: "EN"
lang_links: "<li><a href=\"/\" hreflang=\"en-GB\" lang=\"en-GB\" aria-current=\"true\">English (GB)</a></li><li><a href=\"/fr/\" hreflang=\"fr\" lang=\"fr\">Français</a></li>"
top_2_label: "FAQ"
top_2_url: "/faq/"
ver_links: "<li><a href=\"/\" aria-current=\"true\">v0.0.1</a></li>"
foot_1_label: "Help"
foot_1_url: "/faq/"
foot_2_label: "Ask the docs"
foot_2_url: "/?open=ask"
footer_note: "Documentation made for clear answers"
t_skip: "Skip to content"
t_menu: "Sections"
t_search: "Search docs"
t_links: "Project links"
t_version: "Docs version"
t_language: "Language"
t_mode: "Colour theme:"
t_mode_system: "System"
t_mode_light: "Light"
t_mode_dark: "Dark"
t_sections: "Documentation sections"
t_breadcrumb: "Breadcrumb"
t_home: "Docs"
t_toc: "On this page"
t_pagination: "Page navigation"
t_prev: "Previous"
t_next: "Next"
t_dialog: "Search and ask"
t_tab_search: "Search docs"
t_tab_ask: "Ask the docs"
t_close: "Close"
t_search_query: "Search query"
t_search_placeholder: "Search every page…"
t_search_hint: "Type to search every page. Results are ranked offline, in your browser."
t_no_match: "No matches. Try a different phrase."
t_ask_label: "Ask a question about the documentation"
t_ask_placeholder: "For example: how do I update the search index?"
t_ask_button: "Ask"
t_assistant_fallback: "The assistant is unavailable. Showing documentation results instead."
t_answer_direct: "Direct answer"
t_answer_sources: "Answer sources"
t_answer_sources_lead: "No exact answer. These pages are most likely to help:"
t_answer_none: "No relevant pages found"
t_answer_none_lead: "Try rephrasing the question."
t_source: "Source"
t_match: "match"
t_copy: "Copy"
t_copy_label: "Copy code"
t_copied: "Copied"
t_copied_status: "Code copied to clipboard"
t_install: "Install the docs app"
t_built_with: "Built with"
hero_eyebrow: "A Versatile Environment for Learning and Answers"
hero_title: "Give good answers a great home."
cta_1_label: "Get started →"
cta_1_url: "/getting-started/"
cta_2_label: "View the source"
cta_2_url: "https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/ai"
badge_1: "Searchable guides"
badge_2: "Optional AI endpoint"
badge_3: "Helpful FAQ"
badge_4: "Offline search"
badge_5: "Getting started"
badge_6: "Configuration guide"
# End of theme chrome.
---

<section class="landing-features" aria-labelledby="features-heading">
<h2 class="visually-hidden" id="features-heading">Features</h2>
<article class="landing-feature"><span class="landing-feature-icon" aria-hidden="true" data-icon="◐"></span><h3>Answers close at hand</h3><p>Readers can search your documentation and open relevant pages directly in their browser.</p></article>
<article class="landing-feature"><span class="landing-feature-icon" aria-hidden="true" data-icon="⚙"></span><h3>AI on your terms</h3><p>Use documentation search on its own, or connect your own assistant endpoint for generated answers.</p></article>
<article class="landing-feature"><span class="landing-feature-icon" aria-hidden="true" data-icon="✓"></span><h3>Ready to make yours</h3><p>Adapt the guides, navigation and FAQ to explain your product in English or French.</p></article>
</section>

## Explore the experience

Try the interactive illustration below. Its replies are prepared in advance and it does not connect to an AI model.

<figure class="tui-demo tui-interactive" aria-label="Interactive documentation example">
<div class="tui-demo-titlebar"><span class="tui-demo-dot r"></span><span class="tui-demo-dot y"></span><span class="tui-demo-dot g"></span><span class="tui-demo-title">Documentation assistant · example</span></div>
<div class="tui-demo-body" id="tuiBody"><p class="tui-line dim">Ask about search, themes or getting started.</p><p class="tui-line dim">Type <kbd>help</kbd> for suggestions. <kbd>Ctrl</kbd>+<kbd>L</kbd> clears the conversation.</p></div>
<form class="tui-input-form" id="tuiForm" autocomplete="off" data-thinking="thinking…"><span class="tui-prompt" aria-hidden="true">you ›</span><label class="visually-hidden" for="tuiInput">Type a message to the demonstration</label><input id="tuiInput" type="text" class="tui-input" placeholder="Try: how does search work?" autocomplete="off" spellcheck="false"><button type="submit" class="tui-send">Send</button></form>
<div class="tui-replies" hidden>
<div data-reply data-match="^(help|\?)$"><strong>assistant ›</strong> Try asking about <code>search</code>, <code>theme</code> or <code>getting started</code>.</div>
<div data-reply data-match="search|index"><strong>assistant ›</strong> Sylvane searches an index in your browser. Learn how to update it in <a href="/configuration/">configuration</a>.</div>
<div data-reply data-match="theme|dark|light"><strong>assistant ›</strong> Sylvane includes light and dark modes, plus a system setting.</div>
<div data-reply data-match="start|install|download"><strong>assistant ›</strong> Find the theme archives and setup steps in <a href="/getting-started/">getting started</a>.</div>
<div data-reply><strong>assistant ›</strong> This illustration has a few prepared replies. Use Search docs to find more information.</div>
</div>
</figure>

## Make the theme yours

Sylvane is a static documentation theme for teams that want readers to find answers quickly. It combines English and French guides, browser-based search and an optional assistant endpoint. Choose local-only search to avoid a model service, or connect your own server when generated answers are useful. The theme does not host a model or provide the server itself.

<a class="btn btn-primary" href="https://themes.static-site-generator.com/downloads/ai.zip">Download Sylvane · ZIP</a>

## Where to next

<div class="landing-links">
<a class="landing-link-card" href="/getting-started/"><h3>Getting started</h3><p>Download Sylvane and prepare your documentation.</p></a>
<a class="landing-link-card" href="/configuration/"><h3>Configuration</h3><p>Set up navigation, search and your optional assistant endpoint.</p></a>
<a class="landing-link-card" href="/faq/"><h3>Questions and answers</h3><p>Find practical answers about the theme.</p></a>
</div>
