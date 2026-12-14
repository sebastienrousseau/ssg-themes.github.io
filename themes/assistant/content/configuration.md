---
title: "AI Assistant Configuration Example"
description: "Explore sample configuration for model providers, chat apps, tool approvals and storage in an AI assistant documentation site."
keywords: "configuration, settings, provider, approvals, storage"
author: "Your Organisation"
date: "2026-12-08"
layout: "page"
language: "en-GB"
locale: "en_GB"
name: "Avela"
category: "reference"
translation_key: "configuration"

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
# End of theme chrome.
---

This page demonstrates a fictional assistant configuration. Avela does not supply an assistant application or implement these settings. Replace every key, default and behaviour with the verified configuration of your product before publishing.

In this example, the assistant reads `config.yaml`. A value set on the command line takes precedence over the environment, which takes precedence over the file.

## Provider

| Key | Default | Meaning |
| --- | --- | --- |
| `provider.name` | `local` | Which model provider answers |
| `provider.model` | none | The model the provider runs |
| `provider.timeout` | `60s` | How long one answer may take |

## Approvals

### Approval rules

A rule names a tool and who may approve it. Without a rule, a tool that changes files is refused.

```yaml
approvals:
  - tool: edit
    approvers: [owner]
```

### Read-only mode

Set `approvals.read_only: true` to refuse every tool that writes.

<div class="admonition" data-type="warning"><span class="admonition-title">Warning</span><p>Read-only mode also refuses tools you approved earlier in a session.</p></div>

## Storage

The fictional product stores conversations in a local file. Document where your own product stores data, who can access it, and how readers can delete it.

## Configure the documentation assistant

Avela’s Ask the docs feature searches the local documentation index by default. You can also configure a same-origin endpoint that accepts a question and returns an answer; failures fall back to the local index. The [theme setup notes](https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/assistant#ask-the-documentation) describe the request format and configuration.
