---
name: "Vista"
short_name: "PR"
title: "Book a demonstration | Vista spatial computing theme"
description: "Request a fitting or a hands-on demonstration of a fictional headset. The Vista contact form shows how the theme handles an appointment request."
keywords: "vista contact, headset demonstration, fitting appointment"
author: "SSG Theme Suite"
date: "2026-09-16"
news_publication_date: "2026-09-16"
layout: "contact"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
schema: "page"
changefreq: "yearly"
copyright_year: "2026"
form_origin: "https://example.com"
form_action: "https://example.com/enquiries"
nav_contact: "true"
eyebrow: "Demonstrations"
headline: "Try it on before you decide"
lead: "A fitting takes about half an hour: light-seal depth, band size and a guided tour of the environments. The form posts to the endpoint named in this page’s front matter."
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
ui_features: "Features"
ui_specifications: "Specifications"
ui_primary: "Primary"
ui_features_2: "Features"
ui_specifications_2: "Specifications"
ui_json_feed: "JSON Feed"
ui_built_with: "Built with"
ui_static_site_generator: "Static Site Generator"
ui_made_with_ssg: "Made with SSG"
ui_language: "Language"
locale_path: "/vista/"
base_path: "/vista/"
en_current: ' aria-current="true"'
fr_current: ""
translation_key: "contact"
slug_contact: "contact"
slug_features: "features"
slug_specs: "specs"
ui_skip_link: "Skip to main content"
ui_sitemap: "Sitemap"
ui_company: "Company"
ui_product: "Product"
ui_feeds: "Feeds"
ui_footer_note: "A demonstration theme: the device, its specifications and the figures on these pages are illustrative and describe no real product."
ui_form_name: "Your name"
ui_form_email: "Email address"
ui_form_email_hint: "Used only to arrange your appointment."
ui_form_message: "What you would like to try, and where"
ui_form_submit: "Request a demonstration"
---

## What to tell us

- **Where you would like the demonstration.** In a studio, or at your
  office for a team.
- **Whether you wear glasses.** The fitting then includes a check of the
  optical inserts.
- **What you want to try.** Reading documents, watching film or
  developing for the platform: each has its own guided tour.

The headset and the studios are fictional. Nothing you send reaches anyone
until the form is connected to a real service.

## Wiring the form to your service

Set `form_action` in this page's front matter to the address that should
receive appointment requests; it ships aimed at an `example.com`
placeholder. Vista's content security policy accepts form posts to this
site and to one extra origin, `form_origin`, so update both fields together
or the browser will block the request.
