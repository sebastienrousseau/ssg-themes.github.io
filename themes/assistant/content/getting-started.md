---
title: "AI Assistant Documentation: Getting Started"
description: "Follow a sample setup for an AI assistant, from choosing a model provider to connecting a chat app and starting a conversation."
keywords: "install, getting started, first conversation, chat app, provider"
author: "Your Organisation"
date: "2026-12-08"
layout: "page"
language: "en-GB"
locale: "en_GB"
name: "Avela"
category: "getting-started"
translation_key: "getting-started"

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
jsonld_kind: "howto"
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

This guide demonstrates how you might document a fictional AI assistant. Avela supplies the documentation theme, not the assistant application. The commands, provider names and integrations below are examples; replace them with verified steps for your own product.

## Before you publish

1. Replace the placeholder download URL and confirm the installation steps on a supported system.
2. Document your real model providers, prerequisites and supported integrations.
3. Update the navigation, search index and FAQ to match the pages you publish.
4. Test a first conversation and document any approval or privacy choices.

For the theme files and configuration, see the [Avela source and setup notes](https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/assistant).

## Install

This example uses a placeholder download address. Replace it with your product’s release URL and installation steps before publishing.

```sh
curl -LO https://example.com/releases/assistant-1.0.0.tar.gz
tar -xzf assistant-1.0.0.tar.gz
./assistant --version
```

<div class="admonition" data-type="tip"><span class="admonition-title">Tip</span><p>Document how readers can verify a release before they run it.</p></div>

## Choose a provider

Set the model provider in `config.yaml`. The assistant reads it at start-up.

```yaml
provider:
  name: local
  model: your-model
```

## Connect a chat app

Turn on one chat app first. You can add more once the first one works.

| Chat app | Needs | Notes |
| --- | --- | --- |
| Team chat | A bot token | Answers in the channels you invite it to |
| Email | An IMAP account | Replies to messages sent to one address |

## Hold a first conversation

Start the assistant in the terminal and ask it something.

```sh
./assistant chat
```

<div class="admonition" data-type="note"><span class="admonition-title">Note</span><p>This example describes an approval step for tools that change files. Verify the behaviour for your own product. See <a href="/faq/">Questions and answers</a>.</p></div>
