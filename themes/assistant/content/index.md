---
title: "Avela | AI Assistant Documentation Template"
description: "Create documentation for a self-hosted AI assistant with searchable guides, an interactive terminal example and responsive English and French layouts."
keywords: "ai assistant, self-hosted, chat apps, model providers, tool approvals, documentation"
author: "Your Organisation"
date: "2026-12-08"
layout: "index"
language: "en-GB"
locale: "en_GB"
name: "Avela"
category: "welcome"
translation_key: "home"
hero_lead: "Avela is a documentation theme for AI products. Publish searchable guides, a helpful FAQ and a sample terminal, with an optional connection to your own assistant service."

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
jsonld_kind: ""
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
hero_eyebrow: "AI assistant documentation template"
hero_title: "Give good answers a great home."
cta_1_label: "Get started →"
cta_1_url: "/getting-started/"
cta_2_label: "View the source"
cta_2_url: "https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/assistant"
badge_1: "Searchable guides"
badge_2: "Optional AI endpoint"
badge_3: "Sample FAQ"
badge_4: "Offline search"
badge_5: "Getting started"
badge_6: "Configuration guide"
# End of theme chrome.
---

<section class="landing-features" aria-labelledby="features-heading">
<h2 class="visually-hidden" id="features-heading">Features</h2>
<article class="landing-feature"><span class="landing-feature-icon" aria-hidden="true" data-icon="◐"></span><h3>Answers close at hand</h3><p>Readers can search the documentation and browse relevant pages directly in their browser.</p></article>
<article class="landing-feature"><span class="landing-feature-icon" aria-hidden="true" data-icon="⚙"></span><h3>AI on your terms</h3><p>Use local documentation search on its own, or connect your own assistant endpoint for generated answers.</p></article>
<article class="landing-feature"><span class="landing-feature-icon" aria-hidden="true" data-icon="✓"></span><h3>Ready to make yours</h3><p>Adapt the sample guides, navigation and FAQ to explain your own product in English or French.</p></article>
</section>

## Explore a sample conversation

This interactive example uses prepared responses. It runs in your browser and does not connect to an AI model.

<figure class="tui-demo tui-interactive" aria-label="Interactive terminal demo: type help to see what it answers">
<div class="tui-demo-titlebar"><span class="tui-demo-dot r"></span><span class="tui-demo-dot y"></span><span class="tui-demo-dot g"></span><span class="tui-demo-title">assistant chat · demo</span></div>
<div class="tui-demo-body" id="tuiBody"><p class="tui-line dim">$ assistant chat</p><p class="tui-line dim">session 4f2a · provider=local · workspace=~/projects</p><p class="tui-line dim">type <kbd>help</kbd> or ask anything · <kbd>Ctrl</kbd>+<kbd>L</kbd> clears</p></div>
<form class="tui-input-form" id="tuiForm" autocomplete="off" data-thinking="thinking…"><span class="tui-prompt" aria-hidden="true">you ›</span><label class="visually-hidden" for="tuiInput">Type a message to the demo assistant</label><input id="tuiInput" type="text" class="tui-input" placeholder="try: help, list chat apps, how do approvals work" autocomplete="off" spellcheck="false"><button type="submit" class="tui-send">Send</button></form>
<div class="tui-replies" hidden>
<div data-reply data-match="^(help|\?)$"><strong>assistant ›</strong> Try: <code>list chat apps</code>, <code>list providers</code>, <code>how do approvals work</code>, or ask anything else.</div>
<div data-reply data-match="chat|apps?"><strong>assistant ›</strong> Every chat app connects through the same interface. See <a href="/getting-started/">Getting started</a>.</div>
<div data-reply data-match="provider|model" data-tool="→ read config.yaml|← provider settings"><strong>assistant ›</strong> Providers are set in one place. See <a href="/configuration/">Configuration</a>.</div>
<div data-reply data-match="approv|tool"><strong>assistant ›</strong> This sample describes approval rules. See <a href="/faq/">Questions and answers</a>.</div>
<div data-reply><strong>assistant ›</strong> I have no answer for that in this demo. Try <code>help</code>, or press <kbd>Ctrl</kbd>+<kbd>K</kbd> to search the docs.</div>
</div>
</figure>

## Make the theme yours

Avela is a static documentation theme, not an AI assistant application. The guides below use a fictional product to demonstrate the layout. Before publishing, replace the sample commands, capabilities, links and policies with information verified for your product.

Start with the [theme source and setup notes](https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/assistant), then adapt the [sample configuration](/configuration/) and [FAQ](/faq/).

## Example installation

These commands use a placeholder address. Replace it with your product’s release URL before publishing.

<div class="tabs" data-tabs="install">
  <div class="tab-list" data-label="Install method">
    <button type="button" data-selected>Package</button>
    <button type="button">Container</button>
  </div>
  <div class="tab-panel">

```sh
curl -LO https://example.com/releases/assistant-1.0.0.tar.gz
tar -xzf assistant-1.0.0.tar.gz
./assistant --version
```

  </div>
  <div class="tab-panel">

```sh
podman run --rm -it example.com/assistant:1.0.0 --version
```

  </div>
</div>

## Where to next

<div class="landing-links">
<a class="landing-link-card" href="/getting-started/"><h3>Getting started</h3><p>Install, connect a chat app and hold a first conversation.</p></a>
<a class="landing-link-card" href="/configuration/"><h3>Configuration</h3><p>Explore example settings and learn how to adapt the documentation.</p></a>
<a class="landing-link-card" href="/faq/"><h3>Questions and answers</h3><p>Answers about this theme and its sample assistant.</p></a>
</div>
