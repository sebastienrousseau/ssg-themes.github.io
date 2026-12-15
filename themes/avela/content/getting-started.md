---
title: "Get Started with the Avela Documentation Theme"
description: "Download Avela, explore its layouts and content, and prepare your documentation site with searchable guides and your own brand."
keywords: "Avela, documentation theme, installation, static site generator"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
locale: "en_GB"
name: "Avela"
category: "getting-started"
alternate_en: "getting-started/"
alternate_fr: "fr/getting-started/"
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
org_name: "SSG Theme Suite"
org_url: "https://themes.static-site-generator.com/"
search_index: "/search.json"
qa_index: "/qa.json"
sw_url: ""
jsonld_kind: "howto"
top_1_label: "Source"
top_1_url: "https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/avela"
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

Avela gives your documentation a clear starting point: responsive layouts, search, a question-and-answer panel and light and dark themes. It is a documentation theme, not an AI assistant application.

## Get the theme

Download the [Avela ZIP archive](https://themes.static-site-generator.com/downloads/avela.zip) or [tar.gz archive](https://themes.static-site-generator.com/downloads/avela.tar.gz). You can also browse the [theme source](https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/avela).

## Build a local copy

You need Python 3, `unzip` and ssg 0.0.77. The sequence below was tested with the theme ZIP and ssg 0.0.77 on Linux. Start in an empty working directory and put the downloaded `avela.zip` there:

```sh
mkdir -p themes
unzip avela.zip -d themes
ssg build -f themes/avela/ssg.toml
cp -R themes/avela/assets/_root/. public/avela/
python3 -m http.server 8000 --directory public/avela
```

Open `http://localhost:8000/`. The build writes the home page to `public/avela/index.html`. The copy step publishes the logo and search indexes where the theme expects them. Stop the server with Ctrl+C.

If `ssg` is not found, install the generator and check that it is on your PATH. If search has no results or the logo is missing, repeat the copy step after the build. The configuration’s `base_url` is a placeholder for your own domain: set it before publishing and verify the generated canonical URLs.

## Explore the files

The `_layouts/` directory holds the page layouts and styles. Write pages in `content/` and update the shared navigation and interface labels in `chrome/chrome.toml`. The theme README explains the available keys and generator configuration.

## Make it your own

1. Replace the Avela branding, navigation and sample pages with your own product information.
2. Set your site URL in the generator configuration and verify page titles and descriptions.
3. Rebuild the search and question indexes after changing the content.
4. Build and review your site at different screen sizes, then test navigation and links.

Continue with [configuration](/configuration/) for search, language and assistant options, or browse the [FAQ](/faq/).
