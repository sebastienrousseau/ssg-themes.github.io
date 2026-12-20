---
name: "Dicewright"
title: "Made with Static Site Generator | Dicewright"
description: "How Static Site Generator builds the Dicewright passphrase tool as plain static pages, and how Skeletonic styles its controls, both kept free of trackers."
keywords: "Static Site Generator, SSG, Skeletonic, static passphrase generator"
author: "SSG Theme Suite"
date: "2026-10-10"
layout: "page"
language: "en-GB"
lang_code: "EN"
schema: "page"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-generator"
theme_colour: "#07523d"
brand_mark: "D"
footer_note: "Dicewright is a fictional sample brand for the Generator theme. Every result on this page is generated on your own device."
locale_path: "/generator/"
base_path: "/generator/"
alt_locale_path: "/generator/fr/"
alt_lang: "fr"
alt_lang_code: "FR"
alt_lang_name: "Français"
label_skip: "Skip to main content"
label_theme: "Change colour theme"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_theme_system: "System"
nav_menu: "Menu"
nav_label: "Main navigation"
nav_generator: "Generator"
nav_method: "How it works"
nav_privacy: "Privacy"
nav_uses: "Uses"
nav_faq: "FAQ"
nav_cta: "Generate"
nav_about: "About"
nav_contact: "Contact"
slug_about: "about"
slug_contact: "contact"
slug_made_with: "made-with-static-site-generator"
foot_made_with: "Made with Static Site Generator"
brand_name: "Dicewright"
brand_badge: "Sample"
repo_url: "https://example.com/source"
releases_url: "https://example.com/releases"
security_url: "https://example.com/security"
license_url: "https://example.com/licence"
footer_tagline: "A free passphrase and password generator that runs in your browser and keeps nothing."
foot_tool: "Generator"
foot_generator: "Make a passphrase"
foot_method: "How it works"
foot_dice: "Roll one with dice"
foot_privacy: "Privacy"
foot_project: "Project"
foot_source: "Source code"
foot_releases: "Releases"
foot_llms: "llms.txt"
foot_legal: "Legal"
foot_security: "Security policy"
foot_licence: "Licence"
foot_wordlist: "EFF word list (CC BY 3.0 US)"
translation_key: "made-with"
eyebrow: "Made with Static Site Generator"
headline: "A generator built by a generator."
lead: "This sample tool is a handful of static files: no server works out your passphrase, and none could."
---

Dicewright is built with [Static Site Generator](https://static-site-generator.com/), an open-source
site builder written in Rust ([source on GitHub](https://github.com/sebastienrousseau/static-site-generator)), and styled with
[Skeletonic](https://skeletonic.com/).

## What Static Site Generator does here

It turns the Markdown and front matter of each page into plain HTML, in English
and French, with the links between the two editions, the sitemaps and the
`llms.txt` summary. Every page carries a same-origin Content Security Policy,
and scripts and stylesheets are pinned with integrity hashes. The passphrase
word list travels inside the page script, so once a page has loaded, nothing
else needs fetching to generate.

## What Skeletonic does here

Skeletonic supplies the base layer of the stylesheet: the reset, the type and
spacing scale and the accessible defaults. The theme builds its tool card,
sliders and dice on top of it.

## See more themes

Generator is one theme in the [SSG themes gallery](https://themes.static-site-generator.com/), where every
theme is checked for AAA contrast, keyboard use and page weight before it is
published.
