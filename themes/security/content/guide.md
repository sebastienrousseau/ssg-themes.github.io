---
title: "How Security works: approving a command, step by step"
description: "How Security signs a command with your security key, how the server verifies it, and which algorithms protect each step."
keywords: "Security guide, security model, passkey, hardware key, verifier"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "Guide"
headline: "How Security approves a command"
subtitle: "From the key on your desk to the command on the server, step by step."
last_reviewed: "2026-12-08"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
name: "Security"
short_name: "Security"
author: "Your Company"
brand_name: "Security"
brand_dot: "."
label_home: "Security home page"
label_skip: "Skip to content"
label_theme: "Colour theme:"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_theme_system: "System"
label_sitemap: "Sitemap"
repo_url: "https://example.com/your-tool/source/"
repo_label: "Security source code"
logo: ""
logo_type: ""
touch_icon: ""
img_origin: ""
banner: ""
banner_local: "images/screenshot.png"
banner_alt: "Security home page"
org_type: "Organization"
org_name: "Your Company"
org_url: "https://example.com/"
copyright_years: "2026"
licence_lead: "Security is licensed under the"
licence_label: "MIT License"
licence_url: "https://example.com/your-tool/licence/"
app_name: "Security"
app_description: "A command-line tool that runs a remote command only after a fresh approval from a hardware security key."
app_category: "SecurityApplication"
app_os: "macOS, Linux, Windows"
app_license: "https://opensource.org/license/mit"
label_nav: "Main navigation"
translation_key: "guide"
home_rel: ""
slug_made_with: "made-with-static-site-generator/"
label_made_with: "Made with Static Site Generator"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ""
label_search: "Search"
search_placeholder: "Search documentation..."
search_close: "close"
search_navigate: "navigate"
search_open: "open"
search_none: "No results found"
search_none_for: "No results for “{q}”"
search_count_one: "{n} result found"
search_count: "{n} results found"
---
## The life of a command

You type a command on your laptop. Security asks the server for a one-time challenge. Your security key signs it when you touch the key. The signed request then travels to the server over SSH.

```sh
security my-server "uptime"
```

## The security model

The server hands every session to a verifier before anything runs. The
verifier checks the signature against the keys it knows, refuses a
challenge it has seen before and refuses a request signed for another site.

## Algorithms

Signatures use the algorithms your security key supports. Security encrypts each request before it leaves your laptop. Read the release notes for what is
post-quantum today and what is not.
