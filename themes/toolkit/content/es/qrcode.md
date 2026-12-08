---
name: "Your Library"
short_name: "Your Library"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "es-ES"
translation_key: "qrcode"
schema: "page"
changefreq: "monthly"
title: "Códigos QR | Your Library"
description: "Genere códigos QR en PNG o SVG con el módulo qr de Your Library y cambie su color."
keywords: "código QR en Rust, Your Library qr, código QR PNG, código QR SVG"
eyebrow: "Códigos QR"
headline: "Genere códigos QR en PNG o SVG"
lead: "El módulo qr convierte una cadena en un código QR que puede guardar como imagen PNG o como marcado SVG."
lang_code: "ES"
locale_path: "/es/"
label_skip: "Saltar al contenido principal"
label_home: "Inicio de Your Library"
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
foot_licence: "Your Library es software libre bajo la licencia MIT."
foot_built: "Hecho con"
cta_primary: "Ver las funciones"
cta_secondary: "Referencia de la API"
cta_source: "Ver el código fuente"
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
software_description: "Una biblioteca de Rust con pequeñas funciones de utilidad para fechas, hashing, registros, códigos QR y números aleatorios."
package_label: "Paquete"
---
## Crear un código QR

Añada la biblioteca, codifique una cadena y guarde el resultado:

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

## Cambiar el color

`colorize` recibe un color RGBA y devuelve la imagen en ese color:

```rust
use your_library::qr::Rgba;

let red = code.colorize(Rgba([255, 0, 0, 255]));
```
