---
title: "Made with Static Site Generator | Data"
description: "How the Data record-validator sample is built: Static Site Generator renders its docs and playground pages, Skeletonic supplies the base styles."
keywords: "static site generator, Skeletonic, record validator website"
layout: "page"
eyebrow: "Colophon"
headline: "How the Data pages are made"
lead: "Static Site Generator builds these pages ahead of time, the same way Data checks records: before anything leaves your side."
author: "SSG Theme Suite"
date: "2026-12-20"
language: "en-GB"
translation_key: "made-with-static-site-generator"
path_en: "made-with-static-site-generator/"
path_fr: "fait-avec-static-site-generator/"
home_rel: ""
slug_solutions: "solutions"
slug_docs: "docs"
slug_innovation: "innovation"
slug_news: "news"
slug_about: "about"
slug_workspace: "workspace"
slug_thanks: "thanks"
slug_made_with: "made-with-static-site-generator/"
label_skip: "Skip to main content"
label_brand_home: "Data home"
label_nav: "Primary navigation"
label_menu: "Menu"
label_nav_solutions: "Solutions"
label_nav_dev: "Developers"
label_nav_dev_menu: "Developers menu"
label_nav_innovation: "Innovation"
label_nav_news: "News"
label_nav_about: "About us"
label_theme: "Colour theme:"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_motion: "Reduce motion"
label_made_with: "Made with Static Site Generator"
label_crumbs: "Breadcrumb"
label_crumb_home: "Home"
label_save: "Save page"
label_back_home: "Back to home"
label_time_left: "Time remaining"
label_about_brand: "About Data"
label_view_source: "View the source"
label_toc: "Contents"
label_anchor: "Link to section: "
label_search: "Search"
label_search_placeholder: "Search documentation..."
label_search_keys: "close|navigate|open"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: " aria-current=\"true\""
fr_current: ""
hreflang: "en"
locale: "en_GB"
name: "Data"
short_name: "Data"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-20"
copyright_year: "2026"
form_origin: "https://example.com"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
brand_name: "Data"
site_origin: "https://example.com"
image_origin: "https://cloudcdn.pro"
form_host: "https://example.com"
form_action: "https://example.com/forms/contact"
social_image: "https://cloudcdn.pro/stocks/images/digital-nodes-1200.webp"
social_image_alt: "An abstract network of connected points of light"
icon_url: ""
touch_icon_url: ""
logo_url: "https://cloudcdn.pro/stocks/images/digital-nodes-1200.webp"
org_description: "A sample in-browser validator for structured records: check a record, look up its type, export the findings."
repo_url: "https://example.com/source"
bookmark_key: "yourapp:bookmarks"
cta_label: "Check a record"
panel1_url: "/docs/"
panel1_title: "Documentation"
panel1_desc: "The rules, the record types and the command line."
panel2_url: "/playground/"
panel2_title: "Playground"
panel2_desc: "Generate a sample record and look up a status code."
panel3_url: "/faq/"
panel3_title: "Questions"
panel3_desc: "What it checks, what it keeps, what it costs."
panel4_url: "/deadline/"
panel4_title: "Rule change"
panel4_desc: "The new required field, and when it applies."
footer1_title: "Solutions"
footer1_links: "<li><a href=\"/workspace/\">Check a record</a></li><li><a href=\"/deadline/\">Rule change readiness</a></li><li><a href=\"/playground/\">Generate a sample record</a></li><li><a href=\"/solutions/\">All solutions</a></li>"
footer2_title: "Developers"
footer2_links: "<li><a href=\"/docs/\">Documentation</a></li><li><a href=\"/faq/\">Frequently asked questions</a></li><li><a href=\"https://example.com/source\" rel=\"noopener noreferrer\">Source</a></li>"
footer3_title: "About us"
footer3_links: "<li><a href=\"/about/\">Who builds it</a></li><li><a href=\"/innovation/\">What we are building</a></li><li><a href=\"/news/\">News and releases</a></li><li><a href=\"/contact/\">Contact us</a></li>"
footer4_title: "Why trust it"
footer4_links: "<li><a href=\"/legal/\">Legal and privacy</a></li><li><a href=\"/faq/\">How it handles your data</a></li>"
footer5_title: "Subscribe"
footer5_links: "<li><a href=\"/rss.xml\">RSS</a></li><li><a href=\"/atom.xml\">Atom</a></li><li><a href=\"/sitemap.xml\">Sitemap</a></li>"
assurance1: "<strong>Your records never leave your machine.</strong> The app runs inside your tab, and there is no service behind it that could receive what you paste."
assurance2: "<strong>Every finding cites its rule.</strong> Each answer names the rule and the field it came from, so it can be checked rather than taken on trust."
assurance3: "<strong>Open source, permissively licensed.</strong> MIT, with no account, API key or licence server."
footer_status: "Data 1.0 · MIT"
copyright_url: "https://example.com/"
copyright_holder: "Example Co"
legal_note: "Sample content under the MIT licence. <a href=\"/legal/\">Legal and privacy</a>."
nav_legal: "true"
---
## Pages built ahead of time

The documentation, the FAQ, the rule-change notice and the playground page
are all Markdown with front matter.
[Static Site Generator](https://static-site-generator.com/) turns them into
static HTML with the Data theme's layouts.

It also writes the RSS and Atom feeds and the sitemap listed in the footer.
You download the finished page. The record checks run in your browser tab.

Static Site Generator is open source. Its code lives in the
[static-site-generator GitHub
repository](https://github.com/sebastienrousseau/static-site-generator).

## Skeletonic for the styling

[Skeletonic](https://skeletonic.com/) gives every page the same
foundations: type scale, spacing and colour tokens. The Data theme adds
the panels, the workspace and the findings tables on top.

## A fictional product

Data and Example Co are sample names for the Data theme. You can find more
themes built with the same generator in the
[SSG themes gallery](https://themes.static-site-generator.com/).
