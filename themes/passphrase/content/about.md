---
name: "Passphrase"
title: "About Passphrase: password generator theme for SSG"
description: "How the Passphrase theme presents local password generation with verifiable client-side entropy."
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
footer_note: "Sample content, MIT licensed. Entropy is generated entirely on your machine."
cta_primary: "Explore generator"
eyebrow: "About the theme"
headline: "Cryptographic integrity by default."
lead: "A sample page for a zero-dependency password generator that security teams and developers can inspect."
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
label_start: "Contact security team"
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
footer_tagline: "Zero-dependency password and Diceware passphrase generator for developers, security engineers and privacy-conscious users."
translation_key: "about"
---

This sample page describes a password generator built for teams that want full
transparency over how their keys and passwords are generated.

The generator runs entirely client-side using native browser primitives
(`window.crypto.getRandomValues`) and well-documented algorithms.

## Key Pillars

1. **Client-side isolation**: the Content Security Policy forbids outbound network connections, third-party analytics and dynamic code execution.
2. **Standard Diceware tables**: a list of 7,776 distinct English words, one per five dice rolls.
3. **Information-theoretic strength**: Shannon entropy gives reproducible strength figures without subjective scoring.
4. **Accessibility**: WCAG 2.2 AAA colour contrast targets across interactive controls.
