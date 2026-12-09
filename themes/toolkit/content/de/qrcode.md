---
name: "Your Library"
short_name: "Your Library"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "de-DE"
translation_key: "qrcode"
schema: "page"
changefreq: "monthly"
title: "QR-Codes | Your Library"
description: "QR-Codes als PNG oder SVG mit dem Modul qr von Your Library erzeugen und ihre Farbe ändern."
keywords: "Rust QR-Code, Your Library qr, QR-Code PNG, QR-Code SVG"
eyebrow: "QR-Codes"
headline: "QR-Codes als PNG oder SVG erzeugen"
lead: "Das Modul qr macht aus einer Zeichenkette einen QR-Code, den Sie als PNG-Bild oder als SVG-Markup speichern."
lang_code: "DE"
locale_path: "/de/"
label_skip: "Zum Hauptinhalt springen"
label_home: "Your Library Startseite"
label_menu: "Menü"
label_nav: "Hauptnavigation"
label_langs: "Sprache"
label_theme: "Farbschema"
label_theme_light: "Hell"
label_theme_dark: "Dunkel"
label_theme_system: "System"
nav_home_label: "Start"
nav_functions_label: "Funktionen"
nav_qrcode_label: "QR-Codes"
nav_about_label: "Über"
foot_library: "Bibliothek"
foot_docs: "API-Referenz"
foot_project: "Projekt"
foot_source: "Quellcode"
foot_releases: "Versionen"
foot_readme: "README"
foot_site: "Diese Website"
foot_site_source: "Quellcode der Website"
foot_sitemap: "Sitemap"
foot_licence: "Your Library ist freie Software unter der MIT-Lizenz."
foot_built: "Erstellt mit"
cta_primary: "Funktionen ansehen"
cta_secondary: "API-Referenz"
cta_source: "Quellcode ansehen"
cta_home: "Zur Startseite"
nav_qrcode: "true"
alt_en: "/qrcode/"
en_current: ""
alt_de: "/de/qrcode/"
de_current: " aria-current=\"true\""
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
software_description: "Eine Rust-Bibliothek mit kleinen Hilfsfunktionen für Datum und Uhrzeit, Hashing, Logging, QR-Codes und Zufallszahlen."
package_label: "Paket"
---
## Einen QR-Code erzeugen

Binden Sie die Bibliothek ein, kodieren Sie eine Zeichenkette und
schreiben Sie das Ergebnis:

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

## Die Farbe ändern

`colorize` nimmt eine RGBA-Farbe und gibt das Bild in dieser Farbe
zurück:

```rust
use your_library::qr::Rgba;

let red = code.colorize(Rgba([255, 0, 0, 255]));
```
