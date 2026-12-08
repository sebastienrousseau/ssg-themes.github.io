---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "es-ES"
translation_key: "qrcode"
schema: "page"
changefreq: "monthly"
title: "Códigos QR en Rust | Mini Functions"
description: "Genere códigos QR en Rust como PNG o SVG con el módulo qr de mini-functions 0.0.13, y pase el mismo código al crate qrc que reexporta."
keywords: "código QR en Rust, qrc, mini-functions qr, código QR PNG, código QR SVG"
eyebrow: "Códigos QR"
headline: "Genere códigos QR en PNG o SVG"
lead: "El módulo qr de mini-functions reexporta el crate qrc. Las mismas llamadas funcionan con qrc por sí solo."
lang_code: "ES"
locale_path: "/es/"
label_skip: "Saltar al contenido principal"
label_home: "Inicio de Mini Functions"
label_menu: "Menú"
label_nav: "Principal"
label_langs: "Idioma"
label_theme: "Tema de color"
label_theme_light: "Claro"
label_theme_dark: "Oscuro"
label_theme_system: "Sistema"
nav_home_label: "Inicio"
nav_functions_label: "Funciones"
nav_qrcode_label: "Códigos QR"
nav_about_label: "Acerca de"
foot_library: "Biblioteca"
foot_docs: "Referencia de la API"
foot_project: "Proyecto"
foot_source: "Código fuente"
foot_releases: "Versiones"
foot_readme: "README"
foot_site: "Este sitio"
foot_site_source: "Código del sitio"
foot_sitemap: "Mapa del sitio"
foot_licence: "Mini Functions es software libre bajo la Apache License 2.0 o la licencia MIT, a su elección."
foot_built: "Hecho con"
cta_primary: "Elegir un sustituto"
cta_secondary: "API en docs.rs"
cta_source: "Código en GitHub"
cta_home: "Ir a la página de inicio"
nav_qrcode: "true"
alt_en: "/qrcode/"
en_current: ""
alt_de: "/de/qrcode/"
de_current: ""
alt_es: "/es/qrcode/"
es_current: " aria-current=\"true\""
alt_fr: "/fr/qrcode/"
fr_current: ""
---
## Crear un código QR

Añada los crates:

```shell
cargo add qrc image
```

Después codifique una cadena y guárdela:

```rust
use qrc::QRCode;

let code = QRCode::from_string("https://minifunctions.com/".to_string());

// Una imagen PNG de 512 por 512 píxeles.
let png = code.to_png(512);
png.save("qrcode.png").expect("write qrcode.png");

// El mismo código como SVG.
let svg = code.to_svg(512);
std::fs::write("qrcode.svg", svg).expect("write qrcode.svg");
```

## Cambiar el color

`colorize` recibe un color `image::Rgba` y devuelve la imagen en ese
color:

```rust
use image::Rgba;

let red = code.colorize(Rgba([255, 0, 0, 255]));
```

## Con mini-functions 0.0.13

`mini_functions::qr::QRCode` es el mismo tipo, así que el código existente
funciona sin cambios hasta que cambie la importación a `qrc::QRCode`. El
ejemplo `example_qr` del repositorio (`cargo run --example example_qr`)
genera un PNG, un PNG en color, un SVG y un PNG redimensionado.
