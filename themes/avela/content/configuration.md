---
title: "Configure Navigation, Search and the Assistant"
description: "Configure Avela navigation, page metadata, local documentation search and an optional assistant endpoint for your static site."
keywords: "Avela configuration, documentation search, metadata, assistant endpoint"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
locale: "en_GB"
name: "Avela"
category: "reference"
alternate_en: "configuration/"
alternate_fr: "fr/configuration/"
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
org_name: "SSG Theme Suite"
org_url: "https://themes.static-site-generator.com/"
search_index: "/search.json"
qa_index: "/qa.json"
sw_url: ""
jsonld_kind: ""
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

Avela uses page front matter for branding, navigation, metadata and interface labels. The shared `chrome/chrome.toml` file keeps those values consistent across pages.

## Update the shared navigation

Edit `chrome/chrome.toml` and `chrome/sidebar.html` in your theme copy. Use the included `scripts/sync-chrome.py` script to apply shared values to the content pages. From the working directory used in [getting started](/getting-started/), apply the shared values with:

```sh
python3 themes/avela/scripts/sync-chrome.py --config themes/avela/chrome/chrome.toml --content themes/avela/content
```

## Set page metadata

Give each page a descriptive title and a useful description that reflects its content. Set your site URL in the generator configuration and check the generated canonical links before publishing. Update social images, author and organisation details for your own site.

## Keep search current

The search dialog reads a local JSON index. The question panel also uses optional question-and-answer pairs. After changing content, rebuild the indexes, build the site and copy the assets:

```sh
python3 themes/avela/scripts/build-search.py
ssg build -f themes/avela/ssg.toml
cp -R themes/avela/assets/_root/. public/avela/
```

See the [search setup notes](https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/avela#ask-the-documentation) for paths and the index format.

## Connect an assistant endpoint

Avela can use local documentation search without a model. To offer generated answers, configure `assistant_endpoint` as a same-origin URL. Your server must accept a JSON request such as `{"question":"How do I install it?"}` and return a JSON object such as `{"answer":"Follow the getting started guide."}`. The server is responsible for model integration and credentials. If the endpoint fails, the interface shows local documentation results instead.

Never put API keys in a browser or a page’s front matter. Explain how questions are processed in your site’s privacy notice.

## Test the endpoint locally

The theme archive includes a local demonstration server. It returns a fixed test response and does not call an AI model. To try the complete request path:

1. Add `assistant_endpoint = "/api/ask"` under `[all]` in `themes/avela/chrome/chrome.toml`.
2. Run the navigation sync command above, then rebuild and copy the assets using the search commands above.
3. From the same working directory, start `python3 themes/avela/examples/assistant_demo.py` and open `http://127.0.0.1:8000/?open=ask`.
4. Ask a question. The panel should show a test response. Stop the server with Ctrl+C.

The example listens only on your own computer and is for testing. To use a real model, implement the same contract on your own server, then add authentication, rate limiting, logging and privacy controls appropriate to your site. A static host cannot execute the server for you. If the server is unavailable, the panel falls back to local results after the request fails or times out. Remove `assistant_endpoint` and resynchronise to return to local-only mode.

## Publish and verify

Set `base_url` in `themes/avela/ssg.toml` to your actual HTTPS site root, rebuild, and upload the **contents** of `public/avela/` to your static host. Configure your host to serve the site from the root; if using a subpath, adjust the root-relative URLs and test them before launch. The local Python server is a preview tool, not a production host.

After publishing, open the homepage and each language, use Search docs, test the FAQ and follow the internal links. Inspect the canonical and language-alternate URLs in the page source. If using an endpoint, verify the response and fallback with your own server. Submit the production sitemap to your search tools only after the URLs are live.
