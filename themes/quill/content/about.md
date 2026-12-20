---
form_origin: "https://example.com"
author: "SSG Theme Suite"
date: "2026-08-30"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
label_made_with: "Made with SSG"
locale_path: "/quill/"
base_path: "/quill/"
en_current: ' aria-current="true"'
fr_current: ""
name: "Quill"
short_name: "QU"
tagline: "Notes on building for the web, slowly and on purpose."
slug_archive: "archive"
slug_about: "about"
nav_home: "Home"
nav_archive: "Archive"
nav_about: "About"
cur_home: ""
cur_archive: ""
cur_about: ' aria-current="page"'
label_skip: "Skip to main content"
label_menu: "Menu"
label_nav: "Main"
label_langs: "Language"
label_theme: "Theme"
label_theme_system: "System"
label_light: "Light"
label_dark: "Dark"
label_crumbs: "Breadcrumb"
label_pager: "Post"
label_prev: "Previous"
label_next: "Next"
label_footer_nav: "Footer"
label_sections: "Sections"
nf_eyebrow: "404"
nf_h: "That page is not here"
nf_lead: "The link may be old, or the post may have been renamed. The archive lists everything that exists."
nf_cta: "Back to the blog"
footer_note: "A typographic blog theme for Static Site Generator, published under MIT. Ada Whitfield is a fictional sample author."
copyright: "© 2026 SSG Theme Suite. Licensed under MIT."
screenshot_alt: "The Quill home page: a large wordmark, a full-bleed photograph and a two-column header for the featured essay."
translation_key: "about"
title: "About this notebook and its checks | Quill"
description: "Who writes this sample notebook, what the Quill theme gives a writer, and which contrast and layout checks run before every build."
keywords: "quill blog theme, typographic blog, about"
eyebrow: "Colophon"
headline: "About this notebook"
lead: "One writer, three essays, and a theme that lets type size and white space carry the hierarchy."
layout: "page"
label_theme_light: "Light"
label_theme_dark: "Dark"
---

This is the sample notebook that ships with **Quill**. Its author, Ada
Whitfield, is fictional; the essays are not filler. Each one is written to
exercise something the theme has to get right: long code lines, tables,
block quotes and headings that wrap at narrow widths.

## Why it looks the way it does

Quill is built for writing that is read from top to bottom. The wordmark is
large and tightly tracked, the featured essay opens under a full-bleed
photograph, and its title and excerpt sit side by side in two columns.
Everything else is black, white and grey, with one rust accent kept for
links. Rank comes from type size and spacing, not from colour.

## What a writer gets

- A home page with one featured essay and two more beneath it
- A post layout with breadcrumbs, a byline, a reading time and links to the
  previous and next essay
- An archive table and this colophon page
- English and French editions linked through `translation_key`, with
  `hreflang` alternates on every page
- System, light and dark schemes, chosen by the reader; the text is readable
  with JavaScript switched off

## What is checked before it ships

Text colours are gated at 7:1 against every ground they appear on, in light
and dark. Quill is one of the themes whose borders and focus rings are held
to 4.5:1, above the 3:1 that WCAG 1.4.11 sets. The built pages are then
opened in a browser and measured: painted text contrast, 44 by 44 pixel
targets, no sideways scrolling from 320 pixels up, and no focus ring hidden
behind another element.
