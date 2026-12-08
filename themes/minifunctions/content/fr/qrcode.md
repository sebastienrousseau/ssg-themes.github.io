---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "qrcode"
schema: "page"
changefreq: "monthly"
title: "Codes QR en Rust | Mini Functions"
description: "Générez des codes QR en Rust au format PNG ou SVG avec le module qr de mini-functions 0.0.13, puis passez le même code au crate qrc."
keywords: "code QR Rust, qrc, mini-functions qr, code QR PNG, code QR SVG"
eyebrow: "Codes QR"
headline: "Générer des codes QR en PNG ou SVG"
lead: "Le module qr de mini-functions réexporte le crate qrc. Les mêmes appels fonctionnent avec qrc seul."
lang_code: "FR"
locale_path: "/fr/"
label_skip: "Aller au contenu principal"
label_home: "Accueil de Mini Functions"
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
foot_licence: "Mini Functions est un logiciel libre sous Apache License 2.0 ou licence MIT, au choix."
foot_built: "Réalisé avec"
cta_primary: "Choisir un remplaçant"
cta_secondary: "API sur docs.rs"
cta_source: "Code sur GitHub"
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
---
## Créer un code QR

Ajoutez les crates :

```shell
cargo add qrc image
```

Puis encodez une chaîne et enregistrez-la :

```rust
use qrc::QRCode;

let code = QRCode::from_string("https://minifunctions.com/".to_string());

// Une image PNG de 512 sur 512 pixels.
let png = code.to_png(512);
png.save("qrcode.png").expect("write qrcode.png");

// Le même code en SVG.
let svg = code.to_svg(512);
std::fs::write("qrcode.svg", svg).expect("write qrcode.svg");
```

## Changer la couleur

`colorize` prend une couleur `image::Rgba` et renvoie l'image dans cette
couleur :

```rust
use image::Rgba;

let red = code.colorize(Rgba([255, 0, 0, 255]));
```

## Avec mini-functions 0.0.13

`mini_functions::qr::QRCode` est le même type : le code existant
fonctionne tel quel jusqu'à ce que vous remplaciez l'import par
`qrc::QRCode`. L'exemple `example_qr` du dépôt
(`cargo run --example example_qr`) produit un PNG, un PNG en couleur, un
SVG et un PNG redimensionné.
