---
name: "Generator"
title: "About Generator | How the generator picks words"
description: "How Generator picks each word and character without bias, how it counts strength in bits, and what this sample generator deliberately leaves out."
keywords: "about Generator, passphrase generator, Diceware, rejection sampling, entropy"
author: "SSG Theme Suite"
date: "2026-10-10"
layout: "page"
language: "en-GB"
lang_code: "EN"
schema: "page"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-generator"
theme_colour: "#fbfbfd"
footer_note: "Generator is a fictional sample brand for the Generator theme. Every result on this page is generated on your own device."
locale_path: "/generator/"
base_path: "/generator/"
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
brand_name: "Generator"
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
translation_key: "about"
eyebrow: "About Generator"
headline: "Pick fairly, count honestly."
lead: "Generator makes passphrases and passwords in your browser, and shows how it made them. It is a sample tool for people who check before they trust."
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---
You get two kinds of result: passphrases of random words and random
passwords. Both run entirely in the page, with no account and no server.

## How Generator picks each word

Every word or character comes from `window.crypto.getRandomValues`. Some
random numbers would favour one part of the list. Generator throws those
away and draws again.

So each word in the 7,776-word list is exactly as likely as any other. The
same goes for each character in the sets you choose.

## How strength is counted in bits

For a fair pick, strength in bits is the number of picks times log₂ of the
number of choices. That gives 12.9 bits per word. A character gives between
3.3 and 6.5 bits, depending on the sets you tick.

The figure describes the method. Once you edit a result by hand, it stops
being exact.

## What Generator leaves out

It does not store, sync or fill in passwords, and it does not stretch or derive
keys. Put the result in the password manager you already use.

## The EFF word list

Passphrases use the EFF large word list. The Electronic Frontier Foundation
publishes it under CC BY 3.0 US.
