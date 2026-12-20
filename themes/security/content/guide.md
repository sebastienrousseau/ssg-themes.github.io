---
title: "How Bascule works: approving a command, step by step"
description: "How Bascule signs a command with your security key, how the server verifies it, and which algorithms protect each step."
keywords: "Bascule guide, security model, passkey, hardware key, verifier"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "Guide"
headline: "How Bascule approves a command"
subtitle: "From the key on your desk to the command on the server, step by step."
last_reviewed: "2026-12-08"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
name: "Bascule"
short_name: "Bascule"
author: "Your Company"
brand_name: "Bascule"
brand_dot: "."
label_home: "Bascule home page"
label_skip: "Skip to content"
label_theme: "Colour theme:"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_theme_system: "System"
label_sitemap: "Sitemap"
repo_url: "https://example.com/your-tool/source/"
repo_label: "Bascule source code"
logo: "/brand/mark.svg"
logo_type: "image/svg+xml"
touch_icon: ""
img_origin: ""
banner: ""
banner_local: "images/screenshot.png"
banner_alt: "Bascule home page"
org_type: "Organization"
org_name: "Your Company"
org_url: "https://example.com/"
copyright_years: "2026"
licence_lead: "Bascule is licensed under the"
licence_label: "MIT License"
licence_url: "https://example.com/your-tool/licence/"
foot_built: "Built with the"
app_name: "Bascule"
app_description: "A command-line tool that runs a remote command only after a fresh approval from a hardware security key."
app_category: "SecurityApplication"
app_os: "macOS, Linux, Windows"
app_license: "https://opensource.org/license/mit"
label_nav: "Main navigation"
---
## The life of a command

You type a command on your laptop. Bascule asks the server for a one-time
challenge, your security key signs it after you touch it, and the signed
request travels to the server over SSH.

```sh
bascule my-server "uptime"
```

## The security model

The server hands every session to a verifier before anything runs. The
verifier checks the signature against the keys it knows, refuses a
challenge it has seen before and refuses a request signed for another site.

## Algorithms

Signatures use the algorithms your security key supports. Requests are
encrypted before they leave your laptop. Read the release notes for what is
post-quantum today and what is not.
