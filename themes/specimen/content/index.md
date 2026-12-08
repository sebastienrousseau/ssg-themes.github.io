---
name: "Your Typeface"
short_name: "Your Typeface"
author: "Your Foundry"
brand_lead: "Your"
brand_tail: "Typeface"
logo: ""
logo_type: ""
img_origin: ""
banner: ""
banner_local: "images/screenshot.png"
org_type: "Organization"
org_name: "Your Foundry"
org_url: "https://example.com/"
org_same_as: ""
copyright_years: "2026"
typeface_name: "Your Typeface"
typeface_description: "A humanist sans-serif typeface with upright and italic styles in five weights, and a Hebrew extension."
typeface_designer: "Type Designer"
typeface_designer_2: ""
nav_1_label: "Latin"
nav_1_url: "/"
nav_1_lang: "en"
nav_1_dir: "ltr"
nav_2_label: "עברית"
nav_2_url: "/hebrew/"
nav_2_lang: "he"
nav_2_dir: "rtl"
nav_3_label: "Licence"
nav_3_url: "/licence/"
nav_4_label: ""
foot_a_1_label: "Your Typeface"
foot_a_1_url: "/"
foot_a_1_lang: "en"
foot_a_1_dir: "ltr"
foot_a_2_label: "Your Typeface עברית"
foot_a_2_url: "/hebrew/"
foot_a_2_lang: "he"
foot_a_2_dir: "rtl"
foot_a_3_url: "https://example.com/download.zip"
foot_b_1_url: "/licence/"
foot_b_2_url: "https://example.com/changelog/"
foot_b_3_url: "https://example.com/source/"
foot_c_1_label: "llms.txt"
foot_c_1_url: "/llms.txt"
foot_c_2_url: "/sitemap.xml"
date: "2026-12-08"
layout: "index"
language: "en-GB"
dir: "ltr"
schema: "page"
changefreq: "monthly"
title: "Your Typeface: a humanist sans-serif typeface specimen"
description: "Your Typeface is a humanist sans-serif with upright and italic styles in five weights. See every weight and style, then download the web fonts and stylesheets."
keywords: "typeface, font, web fonts, sans serif, specimen, weights, styles"
nav_1_current: "true"
has_semibold: "true"
family: "Your Typeface"
sample: "Sphinx of black quartz, judge my vow."
eyebrow: "Typeface specimen"
headline: "Your Typeface"
lead: "A humanist sans-serif with open shapes and a large x-height, drawn for reading on screens, with upright and italic styles in five weights."
cta_download: "Download Your Typeface"
cta_download_href: "https://example.com/download.zip"
cta_other: "Your Typeface עברית"
cta_other_href: "/hebrew/"
cta_other_lang: "he"
styles_title: "Styles"
label_skip: "Skip to main content"
label_home: "Your Typeface home"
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
foot_built: "Built with"
---
## Use the web fonts

Each stylesheet declares one `@font-face` per weight and style, so a
page downloads only the faces it uses. Link the stylesheet for the Latin
faces, and the one for the Hebrew faces on pages that need them:

```html
<link rel="stylesheet" href="/your-typeface.css">
```

Then name the family in your own CSS. This theme reads it from one
custom property, so every heading, label and specimen row follows it:

```css
:root { --font-specimen: "Your Typeface"; }
```

## Licences

The font files are published as they were received, with the copyright
and licence notices embedded in them. Read the
[licence page](/licence/) before you redistribute them.
