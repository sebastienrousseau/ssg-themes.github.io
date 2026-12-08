---
name: "Your Company"
short_name: "Your Company"
title: "Your SDK: the same checks, as a library"
description: "Your SDK exposes every check of your product as a library, for the languages your customers already use."
keywords: "company, products, open source, documentation"
author: "Your Company"
date: "2026-12-08"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Documentation"
headline: "Your SDK"
lead: "The same checks as your product, as a library you call from your own code."
og_locale: "en_GB"
og_image: "https://example.com/images/card.png"
og_image_width: "1200"
og_image_height: "630"
favicon_ico: "/favicon.ico"
favicon_svg: "/favicon.svg"
apple_touch_icon: "/apple-touch-icon.png"
copyright_year: "2026"
copyright_holder: "Your Company"
copyright_url: "https://example.com/"
footer_project_title: "Project"
footer_project_links: '<li><a href="https://git.example.com/your-company/website">Source code</a></li><li><a href="https://git.example.com/your-company/website/security">Security policy</a></li>'
theme_style: "style-company"
theme-color: "#214186"
brand_href: "/"
brand_label: "Your Company home"
brand_text: "Your Company"
brand_logo: "/brand/mark.svg"
brand_logo_dark: "/brand/mark-dark.svg"
brand_logo_width: "32"
brand_logo_height: "32"
nav_links: '<a href="/#build">What we build</a><a href="/#ecosystem">Family</a><a href="/#principles">How we work</a><a href="/#trust">Trust</a><a href="/sdk/">Docs</a><a class="nav-cta" href="/product/">Your product</a>'
footer_brand: "Your Company"
footer_logo: "/brand/mark.svg"
footer_logo_dark: "/brand/mark-dark.svg"
footer_logo_class: "footer-mark"
footer_logo_width: "32"
footer_logo_height: "32"
footer_note: "Evidence you can check, not claims you have to trust."
footer_links_title: "Products"
footer_links: '<li><a href="/product/">Your product</a></li><li><a href="/sdk/">Your SDK</a></li><li><a href="/format/">The report format</a></li>'
footer_license: "This site is released under the MIT licence."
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
