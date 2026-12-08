---
name: "Your Library"
short_name: "Your Library"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "qrcode"
schema: "page"
changefreq: "monthly"
title: "QR codes | Your Library"
description: "Generate QR codes as PNG or SVG with the qr module of Your Library, and change their colour."
keywords: "Rust QR code, Your Library qr, QR code PNG, QR code SVG"
eyebrow: "QR codes"
headline: "Generate QR codes as PNG or SVG"
lead: "The qr module turns a string into a QR code you can save as a PNG image or as SVG markup."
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
nav_qrcode: "true"
alt_en: "/qrcode/"
en_current: " aria-current=\"true\""
alt_de: "/de/qrcode/"
de_current: ""
alt_es: "/es/qrcode/"
es_current: ""
alt_fr: "/fr/qrcode/"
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
## Create a QR code

Add the library, then encode a string and write it out:

```shell
cargo add your-library
```

```rust
use your_library::qr::QrCode;

let code = QrCode::from_str("https://example.com/");

// A 512 by 512 pixel PNG image.
let png = code.to_png(512);
png.save("qrcode.png").expect("write qrcode.png");

// The same code as SVG markup.
let svg = code.to_svg(512);
std::fs::write("qrcode.svg", svg).expect("write qrcode.svg");
```

## Change the colour

`colorize` takes an RGBA colour and returns the image in that colour:

```rust
use your_library::qr::Rgba;

let red = code.colorize(Rgba([255, 0, 0, 255]));
```
