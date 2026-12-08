---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "de-DE"
translation_key: "about"
schema: "page"
changefreq: "monthly"
title: "Über Mini Functions, eine Rust-Bibliothek"
description: "Mini Functions begann 2022 als ein Crate für häufige Aufgaben in Rust. Was es abdeckte, warum es endet und wo Code und Lizenzen liegen."
keywords: "über mini-functions, Sebastien Rousseau, Rust-Bibliothek, veraltet, Lizenz"
eyebrow: "Über"
headline: "Über Mini Functions"
lead: "Eine Rust-Bibliothek mit Hilfs- und Wrapper-Funktionen von Sebastien Rousseau, veröffentlicht von 2022 bis 2026."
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
nav_about: "true"
alt_en: "/about/"
en_current: ""
alt_de: "/de/about/"
de_current: " aria-current=\"true\""
alt_es: "/es/about/"
es_current: ""
alt_fr: "/fr/about/"
fr_current: ""
---
## Was es war

Mini Functions bündelte häufige Aufgaben hinter einer Abhängigkeit: Datum
und Uhrzeit, Passwort-Hashing, Logging, QR-Codes, Zufallszahlen, JSON Web
Tokens und ihre Claims, MD5-Prüfsummen und gemeinsame Konstanten. Jedes
Modul re-exportierte ein kleineres Crate, sodass ein einziges
`use mini_functions::*;` alles einband.

## Der aktuelle Stand

Im November 2026 hat der Autor 0.0.13 als letzte Version veröffentlicht
und die Pflege der Bibliothek beendet. Die
[Seite Funktionen](/de/functions/) nennt für jedes Modul das Crate, das
Sie stattdessen verwenden.

> **Verwenden Sie `cjwt::JWT::validate` nicht**, das `mini-functions` re-exportiert. Die Funktion hat nie ein Token geprüft: Ein korrekt signiertes Token wurde immer abgelehnt, und ein Token mit nur einem Punkt löste einen Panic aus. In 0.0.13 gibt sie immer einen Fehler zurück. Verwenden Sie stattdessen das Crate [`jsonwebtoken`](https://crates.io/crates/jsonwebtoken).

## Lizenz

Mini Functions steht unter der
[Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) und der
[MIT-Lizenz](https://opensource.org/licenses/MIT), nach Ihrer Wahl.

## Diese Website

Die Website wird mit [SSG](https://static-site-generator.com/) aus dem
Repository
[minifunctions.github.io](https://github.com/sebastienrousseau/minifunctions.github.io)
erzeugt. Sie setzt keine Cookies und verwendet keine Analysewerkzeuge.
