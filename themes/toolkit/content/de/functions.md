---
name: "Your Library"
short_name: "Your Library"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "de-DE"
translation_key: "functions"
schema: "page"
changefreq: "monthly"
title: "Funktionen | Your Library"
description: "Die sechs Module von Your Library, was jedes davon tut und mit welchem Typ Sie beginnen."
keywords: "Your Library Module, Rust-Hilfsfunktionen, Datum, Hashing, Logging, QR-Codes, Zufallszahlen"
eyebrow: "Funktionen"
headline: "Sechs Module, je eine Aufgabe"
lead: "Jedes Modul von Your Library funktioniert für sich. Importieren Sie das benötigte und lassen Sie den Rest weg."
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
nav_functions: "true"
alt_en: "/functions/"
en_current: ""
alt_de: "/de/functions/"
de_current: " aria-current=\"true\""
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
software_description: "Eine Rust-Bibliothek mit kleinen Hilfsfunktionen für Datum und Uhrzeit, Hashing, Logging, QR-Codes und Zufallszahlen."
package_label: "Paket"
---
## Module

| Modul | Was es tut | Beginnen mit |
| --- | --- | --- |
| `date` | Datum und Uhrzeit parsen, prüfen und formatieren | `DateTime` |
| `hash` | Passwörter hashen und prüfen | `Hash` |
| `qr` | QR-Codes als PNG oder SVG | `QrCode` |
| `log` | Anwendungslogs in mehreren Formaten | `Logger` |
| `random` | Schnelle Pseudozufallszahlen | `Random` |
| `common` | Mathematische und andere gemeinsame Konstanten | `constants` |

## Module auswählen

Jedes Modul ist ein Feature-Flag. Schalten Sie die Voreinstellungen ab
und nennen Sie die Module, die Sie nutzen:

```toml
[dependencies]
your-library = { version = "1", default-features = false, features = ["date", "qr"] }
```

## Zwei Hinweise

- **Zufallszahlen.** Das Modul `random` ist schnell, aber nicht
  kryptografisch sicher. Verwenden Sie es nicht für Schlüssel, Tokens oder
  Passwörter.
- **Hashing.** Speichern Sie Passwörter mit dem Passwort-Hashing des
  Moduls `hash` (zum Beispiel Argon2), nie mit einem schnellen Digest wie
  SHA-256 allein.
