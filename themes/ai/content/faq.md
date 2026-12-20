---
title: "FAQ: Search, Setup and AI Integration"
description: "Find answers about downloading and configuring Sylvane, updating documentation search, language support and optional AI integration."
keywords: "AI FAQ, documentation theme, search, setup, AI integration"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
locale: "en_GB"
name: "Sylvane"
category: "Help and support"
alternate_en: "faq/"
alternate_fr: "fr/faq/"
translation_key: "faq"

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
jsonld_kind: "faq"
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
# End of theme chrome.
---

Answers about downloading, configuring and publishing the AI documentation theme.

## Getting started

<details class="faq-item"><summary><span>What is Sylvane?</span></summary><div class="faq-answer"><p>Sylvane is a static documentation theme with responsive pages, search, light and dark modes, and an optional assistant endpoint.</p></div></details>

<details class="faq-item"><summary><span>Where can I download Sylvane?</span></summary><div class="faq-answer"><p>Download the ZIP or tar.gz archive from <a href="/getting-started/">getting started</a>, or browse the theme source.</p></div></details>

<details class="faq-item"><summary><span>Does Sylvane include an AI assistant application?</span></summary><div class="faq-answer"><p>No. Sylvane provides the documentation interface. You can connect your own server if you want generated answers.</p></div></details>

<details class="faq-item"><summary><span>How do I change the brand and navigation?</span></summary><div class="faq-answer"><p>Edit the shared chrome configuration and sidebar, then sync those values into your content pages. The <a href="/configuration/">configuration guide</a> explains where to start.</p></div></details>

## Search and answers

<details class="faq-item"><summary><span>Can visitors search without an AI model?</span></summary><div class="faq-answer"><p>Yes. The search and question panel can use local documentation indexes in the browser without a model endpoint.</p></div></details>

<details class="faq-item"><summary><span>How do I update the search index?</span></summary><div class="faq-answer"><p>Follow the <a href="/configuration/#keep-search-current">search update steps</a> after editing content, then publish the updated JSON files.</p></div></details>

<details class="faq-item"><summary><span>Can I connect my own AI service?</span></summary><div class="faq-answer"><p>Yes. Configure a same-origin assistant endpoint. Your server must handle model access and protect any credentials. Follow the <a href="/configuration/#test-the-endpoint-locally">local endpoint test</a> to try the request path.</p></div></details>

<details class="faq-item"><summary><span>What happens if the assistant endpoint is unavailable?</span></summary><div class="faq-answer"><p>The question panel explains that the service is unavailable and shows results from the local documentation index.</p></div></details>

## Publishing and privacy

<details class="faq-item"><summary><span>Are questions sent to a server?</span></summary><div class="faq-answer"><p>Without an assistant endpoint, the question matching and documentation search run in the browser. When an endpoint is configured, questions are sent to that endpoint.</p></div></details>

<details class="faq-item"><summary><span>Where should I store model API keys?</span></summary><div class="faq-answer"><p>Keep credentials on your server. Do not place API keys in page content, front matter or browser code.</p></div></details>

<details class="faq-item"><summary><span>Which languages are included?</span></summary><div class="faq-answer"><p>The theme includes English and French pages and interface labels. You can adapt the content and navigation for your own languages.</p></div></details>

<details class="faq-item"><summary><span>Does Sylvane support dark mode?</span></summary><div class="faq-answer"><p>Yes. Readers can choose light or dark mode, or follow their device setting.</p></div></details>
