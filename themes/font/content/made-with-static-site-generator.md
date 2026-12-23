---
name: "Font"
short_name: "Font"
logo: ""
logo_type: ""
img_origin: ""
banner: ""
banner_local: "images/screenshot.png"
org_type: "Organization"
org_url: "https://example.com/"
org_same_as: ""
copyright_years: "2026"
typeface_name: "Font"
date: "2026-12-08"
translation_key: "made-with-static-site-generator"
layout: "page"
schema: "page"
changefreq: "yearly"
title: "Made with Static Site Generator | Font"
description: "How the Font specimen site is built: Static Site Generator renders the Latin and Hebrew specimens, Skeletonic provides the base styles."
keywords: "type specimen site, static site generator, Skeletonic"
eyebrow: "Colophon"
headline: "Set in the typeface, built with Static Site Generator"
lead: "Static Site Generator builds these specimen pages ahead of time, on a Skeletonic base. A specimen site should show the letters, so here is the machinery in brief."
brand_lead: "Your"
brand_tail: "Typeface"
org_name: "Your Foundry"
author: "Your Foundry"
label_search: "Search"
label_search_placeholder: "Search documentation..."
label_search_close: "close"
label_search_navigate: "navigate"
label_search_open: "open"
typeface_description: "A humanist sans-serif typeface with upright and italic styles in five weights, and a Hebrew extension."
typeface_designer: "Type Designer"
typeface_designer_2: ""
nav_1_label: "Latin"
nav_1_url: "/"
nav_2_label: "Hebrew"
nav_2_url: "/hebrew/"
nav_3_label: "Licence"
nav_3_url: "/licence/"
nav_4_label: ""
foot_a_1_label: "Font"
foot_a_1_url: "/"
foot_a_2_label: "Font Hebrew"
foot_a_2_url: "/hebrew/"
foot_a_3_url: "https://example.com/download.zip"
foot_b_1_url: "/licence/"
foot_b_2_url: "https://example.com/changelog/"
foot_b_3_url: "https://example.com/source/"
foot_c_1_label: "llms.txt"
foot_c_1_url: "/llms.txt"
foot_c_2_url: "/sitemap.xml"
language: "en-GB"
dir: "ltr"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: " aria-current=\"true\""
fr_current: ""
home_rel: ""
label_skip: "Skip to main content"
label_home: "Font home"
label_menu: "Menu"
label_nav: "Primary"
label_theme: "Colour theme"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_theme_system: "System"
foot_a_title: "Typeface"
foot_a_3_label: "Download"
foot_b_title: "Project"
foot_b_1_label: "Licence"
foot_b_2_label: "Changelog"
foot_b_3_label: "Source files"
foot_c_title: "This site"
foot_c_2_label: "Sitemap"
foot_licence: "The fonts keep the licence notices embedded in them; this sample text is under the MIT licence."
label_made_with: "Made with Static Site Generator"
slug_made_with: "made-with-static-site-generator/"
label_w200: "Light 200"
label_w200i: "Light Italic 200"
label_w400: "Regular 400"
label_w400i: "Italic 400"
label_w500: "Semibold 500"
label_w500i: "Semibold Italic 500"
label_w700: "Bold 700"
label_w700i: "Bold Italic 700"
label_w900: "Extra Bold 900"
label_w900i: "Extra Bold Italic 900"
---
## Specimens built ahead of time

The Latin specimen, the right-to-left Hebrew page and the licence notes
are Markdown files with front matter.
[Static Site Generator](https://static-site-generator.com/) sets them
into static HTML with the Font theme's layouts.

It keeps each page's language and text direction in the markup. It also
writes the sitemap and the llms.txt file listed in the footer.

To learn how the generator works, or to report a problem, see the
[Static Site Generator source on
GitHub](https://github.com/sebastienrousseau/static-site-generator).

## Skeletonic spacing under the glyphs

[Skeletonic](https://skeletonic.com/) supplies the base stylesheet:
spacing, a type scale and colour tokens. The Font theme adds the font
declarations, the specimen layout and the list of styles on top. The
letters stay at the centre of every page.

## Placeholder names

Font and Your Foundry are placeholders for your own type family and
studio. The [SSG themes gallery](https://themes.static-site-generator.com/)
shows the other designs made with the same generator.
