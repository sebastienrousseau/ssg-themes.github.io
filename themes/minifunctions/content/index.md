---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "index"
language: "en-GB"
translation_key: "index"
schema: "page"
changefreq: "monthly"
title: "Mini Functions: Rust utility and wrapper functions"
description: "Mini Functions is a Rust library of utility and wrapper functions. Version 0.0.13 is the final release; this site lists the crates to use instead."
keywords: "mini-functions, Rust, utility functions, wrapper functions, deprecated, cmn, dtt, hsh, qrc, rlg, vrd"
eyebrow: "Rust library, final release 0.0.13"
headline: "Utility and wrapper functions for Rust"
lead: "Mini Functions gathered dates, hashing, logging, QR codes, random numbers and JSON Web Token claims behind one crate. It is now deprecated, and each part lives on in a crate you can use directly."
crates_label: "Built on these crates"
features_eyebrow: "What to know"
features_title: "One crate, now retired"
features_lead: "Version 0.0.13 is the last release of mini-functions. Here is what that means for code that depends on it."
feature_one_title: "Deprecated and unmaintained"
feature_one_text: "0.0.13 is the final release. It will receive no further fixes, security fixes included."
feature_two_title: "Move to the underlying crates"
feature_two_text: "Most modules re-export a smaller crate: cmn, dtt, hsh, qrc, rlg and vrd. Depend on them directly."
feature_three_title: "Documented on docs.rs"
feature_three_text: "The API reference for every published version stays on docs.rs, generated from the source."
feature_four_title: "Open source"
feature_four_text: "The code stays on GitHub under the Apache License 2.0 or the MIT licence, at your option."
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
nav_home: "true"
alt_en: "/"
en_current: " aria-current=\"true\""
alt_de: "/de/"
de_current: ""
alt_es: "/es/"
es_current: ""
alt_fr: "/fr/"
fr_current: ""
---
## Should I still use Mini Functions?

Not for new code. Version 0.0.13, published on 7 November 2026, is the
final release of `mini-functions`. It builds with Rust 1.89 or later and
will not be updated again, not even for security fixes.

Code that already depends on it keeps building. To keep receiving fixes,
replace each module with the crate it wraps: the
[functions page](/functions/) lists them side by side.

> **Do not use `cjwt::JWT::validate`**, which `mini-functions` re-exports. It never verified a token: a correctly signed token was always rejected, and a token with a single dot made it panic. In 0.0.13 it always returns an error. Use the [`jsonwebtoken`](https://crates.io/crates/jsonwebtoken) crate instead.

## Where is the documentation?

The API reference is on [docs.rs](https://docs.rs/mini-functions), and
the README and examples are in the
[GitHub repository](https://github.com/sebastienrousseau/mini-functions).
