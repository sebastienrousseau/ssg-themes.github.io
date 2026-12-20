---
name: "Passphrase"
title: "About Passphrase | How the generator picks and counts"
description: "What Passphrase generates, how it picks each character or word without bias, how it counts entropy, and what it deliberately does not do."
author: "SSG Theme Suite"
date: "2026-10-10"
layout: "page"
language: "en-GB"
lang_code: "EN"
lang_change: "Change language"
schema: "page"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-passphrase"
theme_colour: "#055e43"
brand_mark: "P"
footer_note: "Sample project for the Passphrase theme. Every secret is generated on your own device."
cta_primary: "Open the console"
eyebrow: "About Passphrase"
headline: "Pick fairly, count honestly."
lead: "Passphrase is a sample open-source generator for people who want to see how a secret was made before they trust it."
locale_path: "/passphrase/"
base_path: "/passphrase/"
en_current: ' aria-current="true"'
fr_current: ""
label_home: "Passphrase home"
label_menu: "Menu"
label_nav: "Primary"
label_langs: "Language"
label_theme: "Change colour theme"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_theme_system: "System"
label_explore: "Explore"
label_start: "Report a security issue"
label_demo_content: "Demonstration content."
label_made_with: "Made with SSG"
nav_generator: "Generator"
nav_diceware: "Diceware"
nav_entropy: "Entropy"
nav_audit: "Audit"
nav_about: "About"
nav_contact: "Contact"
slug_about: "about"
slug_contact: "contact"
brand_name: "Passphrase"
brand_badge: "Demo"
repo_label: "Source"
repo_url: "https://example.com/source"
package_url: "https://example.com/package"
releases_url: "https://example.com/releases"
docs_url: "https://example.com/docs"
security_url: "https://example.com/security"
license_url: "https://example.com/licence"
cli_command: "passphrase"
footer_tagline: "Open-source password, passphrase and key generator for developers and security engineers, in the browser and the terminal."
translation_key: "about"
pp_nav_main_navigation: "Main navigation"
pp_nav_menu: "Menu"
pp_nav_console: "Console"
pp_nav_why_bits: "Why bits"
pp_nav_modes: "Modes"
pp_nav_terminal: "Terminal"
pp_nav_faq: "FAQ"
pp_nav_change_colour_theme: "Change colour theme"
pp_nav_system: "System"
pp_foot_made_in_london_built: "Made in London. Built with <a class=\"made-with-ssg\" href=\"https://static-site-generator.com/\">SSG</a> and <a href=\"https://skeletonic.com/\">Skeletonic CSS</a>."
pp_foot_what_it_makes: "What it makes"
pp_foot_random_passwords: "Random passwords"
pp_foot_diceware_passphrases: "Diceware passphrases"
pp_foot_long_keys: "Long keys"
pp_foot_honeyword_decoys: "Honeyword decoys"
pp_foot_entropy_readout: "Entropy readout"
pp_foot_get_passphrase: "Get Passphrase"
pp_foot_package: "Package"
pp_foot_source_code: "Source code"
pp_foot_releases: "Releases"
pp_foot_llms_txt_site_summary: "llms.txt (site summary for language models)"
pp_foot_agents_txt_notes_for: "agents.txt (notes for automated agents)"
pp_foot_security: "Security"
pp_foot_security_policy: "Security policy"
pp_foot_licence: "Licence"
label_skip: "Skip to main content"
keywords: "about Passphrase, password generator, Diceware, rejection sampling, entropy"
---

Passphrase makes four kinds of secret: random passwords, Diceware passphrases,
long keys and honeyword decoy sets. It runs as a web console and as a
command-line tool, and both share one word list and one counting rule.

## How a secret is picked

Each character or word comes from `window.crypto.getRandomValues` in the
browser, or the operating system source in the command-line tool. Rejection
sampling discards any random value that would favour part of the set, so every
character or word has exactly the same chance.

## How strength is counted

For a uniform pick, entropy is the number of picks times the bits per pick:
about 6.6 bits per character from the 94-symbol keyboard set, and 12.9 bits per
word from the 7,776-word Diceware list. The console shows that figure for every
setting. It describes the method, so it stops applying once a result is edited
by hand.

## What Passphrase does not do

It does not store, sync or autofill anything, and it does not stretch or derive
keys. Honeyword sets only help if your own login service is built to detect a
decoy being tried.
