---
name: "Your Library"
short_name: "Your Library"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "qrcode"
schema: "page"
changefreq: "monthly"
title: "Codes QR | Your Library"
description: "Générez des codes QR en PNG ou SVG avec le module qr de Your Library, et changez leur couleur."
keywords: "code QR Rust, Your Library qr, code QR PNG, code QR SVG"
eyebrow: "Codes QR"
headline: "Générer des codes QR en PNG ou SVG"
lead: "Le module qr transforme une chaîne en code QR, à enregistrer comme image PNG ou comme balisage SVG."
lang_code: "FR"
locale_path: "/fr/"
label_skip: "Aller au contenu principal"
label_home: "Accueil Your Library"
label_menu: "Menu"
label_nav: "Principale"
label_langs: "Langue"
label_theme: "Thème de couleur"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
nav_home_label: "Accueil"
nav_functions_label: "Fonctions"
nav_qrcode_label: "Codes QR"
nav_about_label: "À propos"
foot_library: "Bibliothèque"
foot_docs: "Référence de l'API"
foot_project: "Projet"
foot_source: "Code source"
foot_releases: "Versions"
foot_readme: "README"
foot_site: "Ce site"
foot_site_source: "Code du site"
foot_sitemap: "Plan du site"
foot_licence: "Your Library est un logiciel libre sous licence MIT."
foot_built: "Réalisé avec"
cta_primary: "Parcourir les fonctions"
cta_secondary: "Référence de l’API"
cta_source: "Voir le code source"
cta_home: "Aller à l'accueil"
nav_qrcode: "true"
alt_en: "/qrcode/"
en_current: ""
alt_de: "/de/qrcode/"
de_current: ""
alt_es: "/es/qrcode/"
es_current: ""
alt_fr: "/fr/qrcode/"
fr_current: " aria-current=\"true\""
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
software_description: "Une bibliothèque Rust de petites fonctions utilitaires pour les dates, le hachage, la journalisation, les codes QR et les nombres aléatoires."
package_label: "Paquet"
---
## Créer un code QR

Ajoutez la bibliothèque, encodez une chaîne et écrivez le résultat :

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

## Changer la couleur

`colorize` prend une couleur RGBA et renvoie l’image dans cette couleur :

```rust
use your_library::qr::Rgba;

let red = code.colorize(Rgba([255, 0, 0, 255]));
```
