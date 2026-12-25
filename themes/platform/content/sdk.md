---
name: "Platform"
short_name: "Platform"
title: "Your SDK: the same checks, as a library"
description: "Your SDK exposes every check of your product as a library, for the languages your customers already use."
keywords: "company, products, open source, documentation"
author: "Platform"
date: "2026-12-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Documentation"
headline: "Your SDK"
lead: "The same checks as your product, as a library you call from your own code."
og_locale: "en_GB"
og_image: "https://cloudcdn.pro/static-site-generator/v1/themes/platform/hero.webp"
og_image_width: "1200"
og_image_height: "774"
favicon_ico: ""
favicon_svg: ""
apple_touch_icon: ""
copyright_year: "2026"
copyright_holder: "Platform"
copyright_url: "https://example.com/"
footer_project_title: "Project"
footer_project_links: '<li><a href="https://git.example.com/your-company/website">Source code</a></li><li><a href="https://git.example.com/your-company/website/security">Security policy</a></li>'
theme_style: "style-company"
theme-color: "#214186"
brand_href: "/"
brand_label: "Platform home"
brand_text: "Platform"
brand_logo: ""
brand_logo_dark: ""
brand_logo_width: "32"
brand_logo_height: "32"
nav_links: '<a href="/#build">What we build</a><a href="/#ecosystem">Family</a><a href="/#principles">How we work</a><a href="/#trust">Trust</a><a href="/sdk/">Docs</a><a class="nav-cta" href="/product/">Your product</a>'
footer_brand: "Platform"
footer_logo: ""
footer_logo_dark: ""
footer_logo_class: "footer-mark"
footer_logo_width: "32"
footer_logo_height: "32"
footer_note: "Evidence you can check, not claims you have to trust."
footer_links_title: "Products"
footer_links: '<li><a href="/product/">Your product</a></li><li><a href="/sdk/">Your SDK</a></li><li><a href="/format/">The report format</a></li>'
footer_license: "This site is released under the MIT licence."
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ""
label_skip: "Skip to main content"
label_menu: "Menu"
label_nav: "Primary"
label_theme: "Change colour theme"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_theme_system: "System"
label_home_page: "Return home"
label_made_with: "Made with Static Site Generator"
slug_made_with: "made-with-static-site-generator/"
translation_key: "sdk"
label_search: "Search"
label_search_placeholder: "Search documentation..."
label_search_close: "close"
label_search_navigate: "navigate"
label_search_open: "open"
label_search_none: "No results found"
label_search_none_for: "No results for"
label_search_found_one: "result found"
label_search_found_many: "results found"
label_search_quote_open: "“"
label_search_quote_close: "”"
label_search_key_escape: "Esc"
label_search_key_enter: "Enter"
---

## Install

```sh
your-package-manager add your-sdk
```

## Run a check

Create a client, name the service and read the result:

```text
client = new Client("https://service.example.com/")
report = client.check()
print(report.score)
```

## Verify a report

Every report carries a signature. The verifier needs no network access and
no account:

```text
verify("report.json")
```
