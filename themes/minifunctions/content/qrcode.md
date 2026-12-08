---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "qrcode"
schema: "page"
changefreq: "monthly"
title: "QR codes in Rust | Mini Functions"
description: "Generate QR codes in Rust as PNG or SVG with the qr module of mini-functions 0.0.13, and move the same code to the qrc crate it re-exports."
keywords: "Rust QR code, qrc, mini-functions qr, QR code PNG, QR code SVG"
eyebrow: "QR codes"
headline: "Generate QR codes as PNG or SVG"
lead: "The qr module of mini-functions re-exports the qrc crate. The same calls work with qrc on its own."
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
nav_qrcode: "true"
alt_en: "/qrcode/"
en_current: " aria-current=\"true\""
alt_de: "/de/qrcode/"
de_current: ""
alt_es: "/es/qrcode/"
es_current: ""
alt_fr: "/fr/qrcode/"
fr_current: ""
---
## Create a QR code

Add the crates:

```shell
cargo add qrc image
```

Then encode a string and write it out:

```rust
use qrc::QRCode;

let code = QRCode::from_string("https://minifunctions.com/".to_string());

// A 512 by 512 pixel PNG image.
let png = code.to_png(512);
png.save("qrcode.png").expect("write qrcode.png");

// The same code as SVG markup.
let svg = code.to_svg(512);
std::fs::write("qrcode.svg", svg).expect("write qrcode.svg");
```

## Change the colour

`colorize` takes an `image::Rgba` colour and returns the image in that
colour:

```rust
use image::Rgba;

let red = code.colorize(Rgba([255, 0, 0, 255]));
```

## With mini-functions 0.0.13

`mini_functions::qr::QRCode` is the same type, so existing code works
unchanged until you switch the import to `qrc::QRCode`. The repository's
`example_qr` example (`cargo run --example example_qr`) writes a PNG, a
coloured PNG, an SVG and a resized PNG.
