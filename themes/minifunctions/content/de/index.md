---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "index"
language: "de-DE"
translation_key: "index"
schema: "page"
changefreq: "monthly"
title: "Mini Functions: Hilfs- und Wrapper-Funktionen für Rust"
description: "Mini Functions ist eine Rust-Bibliothek mit Hilfs- und Wrapper-Funktionen. 0.0.13 ist die letzte Version; diese Seite nennt die Crates als Ersatz."
keywords: "mini-functions, Rust, Hilfsfunktionen, Wrapper-Funktionen, veraltet, cmn, dtt, hsh, qrc, rlg, vrd"
eyebrow: "Rust-Bibliothek, letzte Version 0.0.13"
headline: "Hilfs- und Wrapper-Funktionen für Rust"
lead: "Mini Functions bündelte Datum und Uhrzeit, Hashing, Logging, QR-Codes, Zufallszahlen und JSON-Web-Token-Claims in einem Crate. Es ist jetzt veraltet, und jeder Teil lebt in einem Crate weiter, das Sie direkt nutzen können."
crates_label: "Aufgebaut auf diesen Crates"
features_eyebrow: "Das Wichtigste"
features_title: "Ein Crate im Ruhestand"
features_lead: "Version 0.0.13 ist die letzte Version von mini-functions. Das bedeutet sie für Code, der davon abhängt."
feature_one_title: "Veraltet und nicht mehr gepflegt"
feature_one_text: "0.0.13 ist die letzte Version. Es folgen keine Korrekturen mehr, auch keine Sicherheitskorrekturen."
feature_two_title: "Wechseln Sie zu den Crates darunter"
feature_two_text: "Die meisten Module re-exportieren ein kleineres Crate: cmn, dtt, hsh, qrc, rlg und vrd. Binden Sie diese direkt ein."
feature_three_title: "Dokumentiert auf docs.rs"
feature_three_text: "Die API-Referenz jeder veröffentlichten Version bleibt auf docs.rs, erzeugt aus dem Quellcode."
feature_four_title: "Open Source"
feature_four_text: "Der Code bleibt auf GitHub, unter der Apache License 2.0 oder der MIT-Lizenz, nach Ihrer Wahl."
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
nav_home: "true"
alt_en: "/"
en_current: ""
alt_de: "/de/"
de_current: " aria-current=\"true\""
alt_es: "/es/"
es_current: ""
alt_fr: "/fr/"
fr_current: ""
---
## Sollte ich Mini Functions noch verwenden?

Nicht für neuen Code. Version 0.0.13, veröffentlicht am 7. November 2026,
ist die letzte Version von `mini-functions`. Sie lässt sich mit Rust 1.89
oder neuer bauen und wird nicht mehr aktualisiert, auch nicht für
Sicherheitskorrekturen.

Bestehender Code, der davon abhängt, lässt sich weiter bauen. Wenn Sie
weiterhin Korrekturen erhalten möchten, ersetzen Sie jedes Modul durch das
Crate, das es kapselt: Die [Seite Funktionen](/de/functions/) stellt sie
gegenüber.

> **Verwenden Sie `cjwt::JWT::validate` nicht**, das `mini-functions` re-exportiert. Die Funktion hat nie ein Token geprüft: Ein korrekt signiertes Token wurde immer abgelehnt, und ein Token mit nur einem Punkt löste einen Panic aus. In 0.0.13 gibt sie immer einen Fehler zurück. Verwenden Sie stattdessen das Crate [`jsonwebtoken`](https://crates.io/crates/jsonwebtoken).

## Wo finde ich die Dokumentation?

Die API-Referenz steht auf [docs.rs](https://docs.rs/mini-functions), die
README und die Beispiele im
[GitHub-Repository](https://github.com/sebastienrousseau/mini-functions).
