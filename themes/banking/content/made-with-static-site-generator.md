---
title: "Made with Static Site Generator | Clearwell"
description: "How the Clearwell sample is put together: Static Site Generator writes its reference and try-it pages, Skeletonic sets the mega menu and reading column."
layout: "page"
language: "en-GB"
lang_code: "EN"
site_name: "Clearwell"
label_home: "Clearwell home"
label_nav: "Primary navigation"
label_menu: "Menu"
label_theme: "Colour scheme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_language: "Change language"
label_skip: "Skip to main content"
label_top: "Back to top"
label_breadcrumb: "Breadcrumb"
label_home_crumb: "Home"
label_reviewed: "Last reviewed"
label_copy: "Copy"
label_copied: "Copied!"
label_copy_aria: "Copy code snippet"
label_toc: "On this page"
logo_alt: "Clearwell logo"
cta_label: "Try it live&nbsp;&rsaquo;"
footer_tagline: "Payment files checked before they leave your desk. Replace this line with your own."
translation_key: "made-with-static-site-generator"
home_path: "/banking/"
logo_url: "/banking/logo.svg"
favicon_url: "/banking/favicon.ico"
favicon_sizes: "16x16 32x32 48x48"
og_image: "https://example.com/banking/images/screenshot.png"
og_image_width: "1500"
og_image_height: "1000"
og_image_alt: "Screenshot of the Banking theme home page"
cta_href: "/banking/try/"
nav_items: "<li class=\"has-sub\"><a href=\"/banking/about/\">Product</a><button type=\"button\" class=\"ap-sub-toggle\" aria-expanded=\"false\" aria-controls=\"sub-product\" aria-label=\"Toggle Product submenu\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M6 9l6 6 6-6\"/></svg></button><ul id=\"sub-product\" class=\"ap-sub\"><li><a href=\"/banking/about/\">About</a></li><li><a href=\"/banking/try/\">Try it live</a></li></ul></li><li class=\"has-sub\"><a href=\"/banking/about/#who-it-is-for\">Docs</a><button type=\"button\" class=\"ap-sub-toggle\" aria-expanded=\"false\" aria-controls=\"sub-docs\" aria-label=\"Toggle Docs submenu\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M6 9l6 6 6-6\"/></svg></button><ul id=\"sub-docs\" class=\"ap-sub\"><li><a href=\"/banking/about/#who-it-is-for\">Getting started</a></li></ul></li>"
lang_items: "<a class=\"ap-lang-item\" href=\"/banking/\" hreflang=\"en\" lang=\"en-GB\">English</a><a class=\"ap-lang-item\" href=\"/banking/fr/\" hreflang=\"fr\" lang=\"fr-FR\">Français</a>"
footer_columns: "<div><h2 class=\"footer-heading\">Product</h2><ul class=\"footer-links\"><li><a href=\"/banking/about/\">About</a></li><li><a href=\"/banking/try/\">Try it live</a></li></ul></div><div><h2 class=\"footer-heading\">Docs</h2><ul class=\"footer-links\"><li><a href=\"/banking/about/#who-it-is-for\">Getting started</a></li></ul></div>"
copyright: "&copy; 2026 Example Team. Sample content under the MIT licence."
legal_items: "<li><a href=\"/banking/about/#privacy\">Privacy</a></li><li><a href=\"/banking/about/#terms\">Terms</a></li><li><a href=\"/banking/about/#contact\">Contact</a></li>"
founder_name: "Example Team"
founder_url: "https://example.com/"
same_as: "[]"
author: "Example Team"
date: "2026-12-20"
item_pub_date: "2026-12-20"
reviewed_on: "2026-12-20"
reviewed_on_label: "20 December 2026"
schema: "page"
changefreq: "monthly"
eyebrow: "Colophon"
subtitle: "The tools behind these pages, and what each one is responsible for."
---

# The tools behind Clearwell

## Pages compiled ahead of time

Every Clearwell page, from the product home to the payment-file checker, is
plain HTML written once at build time by
[Static Site Generator](https://static-site-generator.com/). It reads Markdown and front matter, applies
the Banking theme's templates, and writes the English and French editions
side by side with their language links. The generator is open source; its
code lives in the [Static Site Generator repository on GitHub](https://github.com/sebastienrousseau/static-site-generator).

## Layout and colour from Skeletonic

The mega menu, the language menu, the long reference column and the
in-browser tool share one base stylesheet: [Skeletonic](https://skeletonic.com/). The theme's
own rules sit on top of it for the Clearwell palette, and its light and dark
colour pairs are checked against WCAG AAA contrast in the gallery's build.

## Nothing sent elsewhere

No analytics, fonts or scripts load from another host. The try-it page
checks a sample file inside your browser and uploads nothing.

Clearwell is a fictional brand. The Banking theme is one of many in the
[gallery of Static Site Generator themes](https://themes.static-site-generator.com/).
