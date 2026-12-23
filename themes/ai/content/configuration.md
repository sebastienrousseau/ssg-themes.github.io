---
title: "Configure Navigation, Search and the Assistant"
description: "Configure AI navigation, page metadata, local documentation search and an optional assistant endpoint for your static site."
keywords: "AI configuration, documentation search, metadata, assistant endpoint"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
locale: "en_GB"
name: "AI"
category: "reference"
alternate_en: "configuration/"
alternate_fr: "fr/configuration/"
translation_key: "configuration"

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
brand_logo: ""
brand_strong: "AI"
brand_rest: ""
title_suffix: " · AI"
theme_color: "#343bb4"
fonts_css: ""
img_origin: ""
media_origin: ""
favicon_ico: ""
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
lang_change: "Change language"
label_langs: "Language"
en_current: " aria-current=\"true\""
fr_current: ""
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

Each page reads its brand, menus and labels from its front matter. One shared file, `chrome/chrome.toml`, keeps those values the same on every page.

## Update the shared navigation

Edit `chrome/chrome.toml` and `chrome/sidebar.html` in your copy of the theme. Then run `scripts/sync-chrome.py` to copy the shared values into each page. Run it from the folder you used in [getting started](/getting-started/):

```sh
python3 themes/ai/scripts/sync-chrome.py --config themes/ai/chrome/chrome.toml --content themes/ai/content
```

## Set page titles and details

Give each page a clear title and a short description of what it holds. Set your site URL in the generator settings. Check the canonical links before you publish. Then put in your own social images, author and company name.

## Keep search current

The search box reads a JSON index that ships with the site. The question panel can also read a list of set answers. When you change a page, rebuild the indexes, build the site and copy the files:

```sh
python3 themes/ai/scripts/build-search.py
ssg build -f themes/ai/ssg.toml
cp -R themes/ai/assets/_root/. public/ai/
```

The [search setup notes](https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/ai#ask-the-documentation) list the paths and the index format.

## Connect your own assistant

Search works with no model at all. For written answers, set `assistant_endpoint` to a URL on your own site. Your server takes a JSON request such as `{"question":"How do I install it?"}`. It sends back JSON such as `{"answer":"Follow the getting started guide."}`.

Your server talks to the model and holds the keys. If it fails, readers see search results instead.

Never put API keys in the browser or in front matter. Say in your privacy notice how you handle the questions people ask.

## Test the endpoint locally

The theme download includes a small test server. It sends back a fixed reply and never calls an AI model. To try the full round trip:

1. Add `assistant_endpoint = "/api/ask"` under `[all]` in `themes/ai/chrome/chrome.toml`.
2. Run the navigation sync command above, then rebuild and copy the assets using the search commands above.
3. From the same working directory, start `python3 themes/ai/examples/assistant_demo.py` and open `http://127.0.0.1:8000/?open=ask`.
4. Ask a question. The panel should show a test response. Stop the server with Ctrl+C.

The test server runs only on your own computer. For a real model, build a server that takes and sends the same JSON. Add sign-in, rate limits, logs and privacy controls to suit your site.

A static host cannot run that server for you. If the server is down, the panel shows search results once the request fails or times out. To go back to search alone, remove `assistant_endpoint` and run the sync again.

## Publish and verify

Set `base_url` in `themes/ai/ssg.toml` to your real HTTPS address. Rebuild, then upload what is **inside** `public/ai/` to your static host.

Serve the site from the root of the domain. On a subfolder, fix the links that start with `/` and test them first. The local Python server is for preview only.

Once live, open the home page in each language. Try search, read the FAQ and follow the links.

Check the canonical and language links in the page source. If you use an assistant, test its reply and the fallback. Send your sitemap to search tools only once the pages are live.
