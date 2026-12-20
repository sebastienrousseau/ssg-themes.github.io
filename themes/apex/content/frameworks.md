---
name: "Apex"
short_name: "AX"
title: "Portfolio conventions | Apex executive portfolio theme"
description: "The editorial conventions Apex encodes for an advisory portfolio: purpose first, sourced figures, one navigation file and forms with a destination."
keywords: "portfolio content structure, editorial conventions, apex theme"
author: "SSG Theme Suite"
date: "2026-08-11"
layout: "frameworks"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
label_nav: "Primary"
label_menu: "Menu"
label_theme: "Dark theme"
nav_label_home: "Home"
nav_label_projects: "Case studies"
nav_label_frameworks: "Frameworks"
nav_label_about: "About"
nav_label_contact: "Contact"
slug_projects: "projects"
slug_frameworks: "frameworks"
slug_about: "about"
slug_contact: "contact"
schema: "page"
changefreq: "monthly"
copyright_year: "2026"
form_origin: "https://example.com"
news_publication_date: "2026-08-11"
nav_frameworks: "true"
eyebrow: "Frameworks"
headline: "Conventions worth keeping"
lead: "Apex encodes a small number of opinions. Each one is here because removing it measurably costs something."
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
ui_case_studies: "Case studies"
ui_frameworks: "Frameworks"
ui_specifications: "Specifications"
ui_json_feed: "JSON Feed"
ui_built_with: "Built with"
ui_static_site_generator: "Static Site Generator"
ui_built_with_2: "Built with"
ui_made_with_ssg: "Made with SSG"
ui_wcag_2_2_aa: ". WCAG 2.2 AA verified in CI."
ui_language: "Language"
locale_path: "/apex/"
base_path: "/apex/"
en_current: ' aria-current="true"'
fr_current: ""
translation_key: "frameworks"
ui_footer_work: "Work"
ui_footer_theme: "Theme"
ui_footer_feeds: "Feeds"
ui_footer_sitemap: "Sitemap"
ui_footer_licence: "Released under the MIT licence."
label_skip: "Skip to main content"
---

## One idea per page, stated first

Each layout opens with an eyebrow, a headline and a lead paragraph, drawn
from front matter rather than written into the HTML. That gives
screen-reader users the purpose of the page in the first three elements
after the landmark, and gives search engines a description that matches
what the page says.

## Numbers need provenance

Each metric card on the home page carries a sentence under its figure
naming where the figure comes from. A senior client reads a number
without a source as decoration; a number with one reads as evidence.

## Navigation lives in one file

`header.html` is a partial that every layout includes. There is no second
copy to drift, and the current page is marked with `aria-current="page"`
from a front-matter flag such as `nav_projects`.

## Forms must have a destination

`contact.html` reads its endpoint from the `form_action` front-matter
field. The template engine treats an unresolved tag as a build error, so
a contact page without an endpoint fails the build instead of shipping a
form that discards what visitors type.

## Content is content

Page copy is Markdown, not HTML. You can restructure the prose on any page
without opening a layout, and a translator can work on the Markdown alone.
