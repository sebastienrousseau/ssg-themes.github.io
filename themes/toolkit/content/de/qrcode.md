---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "de-DE"
translation_key: "qrcode"
schema: "page"
changefreq: "monthly"
title: "QR-Codes in Rust | Mini Functions"
description: "QR-Codes in Rust als PNG oder SVG erzeugen, mit dem Modul qr von mini-functions 0.0.13, und denselben Code auf das Crate qrc umstellen."
keywords: "Rust QR-Code, qrc, mini-functions qr, QR-Code PNG, QR-Code SVG"
eyebrow: "QR-Codes"
headline: "QR-Codes als PNG oder SVG erzeugen"
lead: "Das Modul qr von mini-functions re-exportiert das Crate qrc. Dieselben Aufrufe funktionieren auch mit qrc allein."
lang_code: "DE"
locale_path: "/de/"
label_skip: "Zum Hauptinhalt springen"
label_home: "Mini Functions Startseite"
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
foot_licence: "Mini Functions ist freie Software unter der Apache License 2.0 oder der MIT-Lizenz, nach Ihrer Wahl."
foot_built: "Erstellt mit"
cta_primary: "Ersatz auswählen"
cta_secondary: "API auf docs.rs"
cta_source: "Quellcode auf GitHub"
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
---
## Einen QR-Code erzeugen

Fügen Sie die Crates hinzu:

```shell
cargo add qrc image
```

Kodieren Sie dann eine Zeichenkette und schreiben Sie sie in Dateien:

```rust
use qrc::QRCode;

let code = QRCode::from_string("https://minifunctions.com/".to_string());

// Ein PNG-Bild mit 512 mal 512 Pixeln.
let png = code.to_png(512);
png.save("qrcode.png").expect("write qrcode.png");

// Derselbe Code als SVG.
let svg = code.to_svg(512);
std::fs::write("qrcode.svg", svg).expect("write qrcode.svg");
```

## Die Farbe ändern

`colorize` nimmt eine Farbe vom Typ `image::Rgba` und gibt das Bild in
dieser Farbe zurück:

```rust
use image::Rgba;

let red = code.colorize(Rgba([255, 0, 0, 255]));
```

## Mit mini-functions 0.0.13

`mini_functions::qr::QRCode` ist derselbe Typ, bestehender Code
funktioniert also unverändert, bis Sie den Import auf `qrc::QRCode`
umstellen. Das Beispiel `example_qr` im Repository
(`cargo run --example example_qr`) schreibt ein PNG, ein farbiges PNG,
ein SVG und ein verkleinertes PNG.
