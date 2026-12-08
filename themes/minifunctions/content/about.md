---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "about"
schema: "page"
changefreq: "monthly"
title: "About Mini Functions, a Rust library"
description: "Mini Functions began in 2022 as one crate for common Rust tasks. What it covered, why it is retired, and where its code and licences live."
keywords: "about mini-functions, Sebastien Rousseau, Rust library, deprecated, licence"
eyebrow: "About"
headline: "About Mini Functions"
lead: "A Rust library of utility and wrapper functions by Sebastien Rousseau, released from 2022 to 2026."
lang_code: "EN"
locale_path: "/"
label_skip: "Skip to main content"
label_home: "Mini Functions home"
label_menu: "Menu"
label_nav: "Primary"
label_langs: "Language"
label_theme: "Colour theme"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_theme_system: "System"
nav_home_label: "Home"
nav_functions_label: "Functions"
nav_qrcode_label: "QR codes"
nav_about_label: "About"
foot_library: "Library"
foot_docs: "API reference"
foot_project: "Project"
foot_source: "Source code"
foot_releases: "Releases"
foot_readme: "README"
foot_site: "This site"
foot_site_source: "Website source"
foot_sitemap: "Sitemap"
foot_licence: "Mini Functions is free software under the Apache License 2.0 or the MIT licence, at your option."
foot_built: "Built with"
cta_primary: "Choose a replacement"
cta_secondary: "API on docs.rs"
cta_source: "Source on GitHub"
cta_home: "Go to the home page"
nav_about: "true"
alt_en: "/about/"
en_current: " aria-current=\"true\""
alt_de: "/de/about/"
de_current: ""
alt_es: "/es/about/"
es_current: ""
alt_fr: "/fr/about/"
fr_current: ""
---
## What it was

Mini Functions put common tasks behind one dependency: dates and times,
password hashing, logging, QR codes, random numbers, JSON Web Tokens and
their claims, MD5 digests and shared constants. Each module re-exported a
smaller crate, so one `use mini_functions::*;` brought them all in.

## Where it stands

In November 2026 its author published 0.0.13 as the final release and
stopped maintaining the library. The [functions page](/functions/) names
the crate to use for each module.

> **Do not use `cjwt::JWT::validate`**, which `mini-functions` re-exports. It never verified a token: a correctly signed token was always rejected, and a token with a single dot made it panic. In 0.0.13 it always returns an error. Use the [`jsonwebtoken`](https://crates.io/crates/jsonwebtoken) crate instead.

## Licence

Mini Functions is dual-licensed under the
[Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) and the
[MIT licence](https://opensource.org/licenses/MIT), at your option.

## This website

The site is built with [SSG](https://static-site-generator.com/) from the
[minifunctions.github.io](https://github.com/sebastienrousseau/minifunctions.github.io)
repository. It sets no cookies and runs no analytics.
