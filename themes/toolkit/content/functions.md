---
name: "Your Library"
short_name: "Your Library"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "functions"
schema: "page"
changefreq: "monthly"
title: "Functions | Your Library"
description: "The six modules of Your Library, what each one does and the type to start from."
keywords: "Your Library modules, Rust utility functions, dates, hashing, logging, QR codes, random numbers"
eyebrow: "Functions"
headline: "Six modules, one job each"
lead: "Every module of Your Library works on its own. Import the one you need and leave the rest out."
lang_code: "EN"
locale_path: "/"
label_skip: "Skip to main content"
label_home: "Your Library home"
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
foot_licence: "Your Library is free software under the MIT licence."
foot_built: "Built with"
cta_primary: "Browse the functions"
cta_secondary: "API reference"
cta_source: "View the source"
cta_home: "Go to the home page"
nav_functions: "true"
alt_en: "/functions/"
en_current: " aria-current=\"true\""
alt_de: "/de/functions/"
de_current: ""
alt_es: "/es/functions/"
es_current: ""
alt_fr: "/fr/functions/"
fr_current: ""
brand_name: "Your Library"
brand_word: "Your"
brand_word_accent: " Library"
software_name: "your-library"
software_language: "Rust"
software_platform: "Rust stable"
software_version: "1.0.0"
license_json: "[\"https://opensource.org/licenses/MIT\"]"
repo_url: "https://example.com/your-library/source/"
releases_url: "https://example.com/your-library/releases/"
readme_url: "https://example.com/your-library/readme/"
docs_url: "https://example.com/your-library/docs/"
package_url: "https://example.com/your-library/package/"
site_repo_url: "https://example.com/your-library/website/"
author_url: "https://example.com/"
author_same_as: "https://example.com/maintainers/"
copyright_years: "2026"
copyright_holder: "The maintainers"
copyright_url: "https://example.com/"
og_image_url: "https://cloudcdn.pro/stocks/images/circuit_board_cityscape-1200.webp"
og_image_width: "1200"
og_image_height: "742"
software_description: "A Rust library of small utility functions for dates, hashing, logging, QR codes and random numbers."
package_label: "Package"
---
## Modules

| Module | What it does | Start with |
| --- | --- | --- |
| `date` | Parse, check and format dates and times | `DateTime` |
| `hash` | Hash and verify passwords | `Hash` |
| `qr` | QR codes as PNG or SVG | `QrCode` |
| `log` | Application logs in several formats | `Logger` |
| `random` | Fast pseudo-random numbers | `Random` |
| `common` | Mathematical and other shared constants | `constants` |

## Choosing modules

Every module is a feature flag. Turn off the defaults and list the ones
you use:

```toml
[dependencies]
your-library = { version = "1", default-features = false, features = ["date", "qr"] }
```

## Two cautions

- **Random numbers.** The `random` module is fast but not
  cryptographically secure. Do not use it for keys, tokens or passwords.
- **Hashing.** Store passwords with the `hash` module's password hashing
  (for example Argon2), never with a fast digest such as SHA-256 on its
  own.
