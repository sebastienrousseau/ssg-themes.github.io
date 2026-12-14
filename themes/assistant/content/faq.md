---
title: "AI Assistant Documentation FAQ"
description: "Explore answers about getting started, model providers, privacy, approvals and searching the documentation."
keywords: "faq, questions, privacy, approvals, providers"
author: "Your Organisation"
date: "2026-12-08"
layout: "page"
language: "en-GB"
locale: "en_GB"
name: "Avela"
category: "Help and support"
translation_key: "faq"

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
brand_mark: "A"
brand_logo: "/avela-mark.svg"
brand_strong: "Avela"
brand_rest: ""
title_suffix: " · Avela"
theme_color: "#343bb4"
fonts_css: ""
img_origin: ""
media_origin: ""
favicon_ico: "/favicon.ico"
favicon_svg: ""
apple_touch_icon: ""
og_image: ""
org_name: "Your Organisation"
org_url: "https://example.com/"
search_index: "/search.json"
qa_index: "/qa.json"
sw_url: ""
jsonld_kind: "faq"
top_1_label: "Source"
top_1_url: "https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/assistant"
ver_current: "1.0"
copyright: "© 2026 Your Organisation. Released under the MIT licence."
sidebar: "<details> <summary>Getting started</summary> <ul><li><a href=\"/\">Overview</a></li><li><a href=\"/getting-started/\">Getting started</a></li></ul> </details> <details> <summary>Reference</summary> <ul><li><a href=\"/configuration/\">Configuration</a></li></ul> </details> <details> <summary>Help</summary> <ul><li><a href=\"/faq/\">Questions and answers</a></li></ul> </details>"
home_url: "/"
lang_code: "EN"
lang_links: "<li><a href=\"/\" hreflang=\"en-GB\" lang=\"en-GB\" aria-current=\"true\">English (GB)</a></li><li><a href=\"/fr/\" hreflang=\"fr\" lang=\"fr\">Français</a></li>"
top_2_label: "FAQ"
top_2_url: "/faq/"
ver_links: "<li><a href=\"/\" aria-current=\"true\">1.0 (latest)</a></li><li><a href=\"https://example.com/releases\">All releases</a></li>"
foot_1_label: "Help"
foot_1_url: "/faq/"
foot_2_label: "Ask the docs"
foot_2_url: "/?open=ask"
footer_note: "A documentation theme with sample content"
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
t_ask_placeholder: "For example: how do I connect a chat app?"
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

## Getting started

These answers explain the Avela documentation theme and its fictional assistant example. Replace product-specific details with verified information before publishing your own site.

<details class="faq-item"><summary><span>How do I get started?</span></summary><div class="faq-answer"><p>Start with the <a href="/getting-started/">getting started guide</a> to understand the example, then replace its fictional steps with instructions tested for your own product.</p></div></details>

<details class="faq-item"><summary><span>Where do I configure the assistant?</span></summary><div class="faq-answer"><p>The example uses a <code>config.yaml</code> file. Command-line values take precedence over environment values, which take precedence over the file. See the <a href="/configuration/">configuration reference</a>.</p></div></details>

<details class="faq-item"><summary><span>Which chat apps can I connect?</span></summary><div class="faq-answer"><p>The example guide describes team chat and email. The integrations available to you depend on the product you deploy and how you configure it.</p></div></details>

## Models and answers

<details class="faq-item"><summary><span>Can I choose a model provider?</span></summary><div class="faq-answer"><p>The fictional assistant configuration illustrates choosing a provider and model in <code>config.yaml</code>. Check your provider’s documentation for available models and requirements.</p></div></details>

<details class="faq-item"><summary><span>Can I search these docs without an AI model?</span></summary><div class="faq-answer"><p>Yes. Open Search docs or Ask the docs to look up information in the documentation index. A site owner can optionally connect an assistant endpoint; if it is unavailable, Ask the docs falls back to the local index.</p></div></details>

<details class="faq-item"><summary><span>What if I cannot find an answer?</span></summary><div class="faq-answer"><p>Try a shorter phrase or a different term, then follow a relevant result to its source. You can also browse the sections in the navigation.</p></div></details>

## Privacy and storage

<details class="faq-item"><summary><span>Where are conversations stored?</span></summary><div class="faq-answer"><p>The fictional example describes conversations kept in a file on the user’s disk. See <a href="/configuration/">Storage</a> for the sample configuration.</p></div></details>

<details class="faq-item"><summary><span>Can I delete a conversation?</span></summary><div class="faq-answer"><p>The fictional example describes storing conversations in a local file. Your own product’s retention and deletion instructions must be checked and documented separately.</p></div></details>

<details class="faq-item"><summary><span>Does the assistant send information to a model provider?</span></summary><div class="faq-answer"><p>When you use a model provider, requests can be sent to that provider. The destination and data handling depend on your chosen provider and configuration. Review its privacy terms before connecting it.</p></div></details>

## Control and approvals

<details class="faq-item"><summary><span>What happens before a tool changes files?</span></summary><div class="faq-answer"><p>The example uses approval rules to control tools that change files. Without a rule, a tool that changes files is refused. Review the <a href="/configuration/">approval settings</a> before enabling tools.</p></div></details>

<details class="faq-item"><summary><span>Can I keep the assistant in read-only mode?</span></summary><div class="faq-answer"><p>Yes. In the example configuration, set <code>approvals.read_only</code> to <code>true</code> to refuse tools that write, including tools previously approved in the session.</p></div></details>

<details class="faq-item"><summary><span>Who can approve a tool?</span></summary><div class="faq-answer"><p>An approval rule names the tool and its permitted approvers. The configuration reference includes an example rule for an owner.</p></div></details>
