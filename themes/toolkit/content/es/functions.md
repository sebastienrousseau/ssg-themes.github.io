---
name: "Your Library"
short_name: "Your Library"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "es-ES"
translation_key: "functions"
schema: "page"
changefreq: "monthly"
title: "Funciones | Your Library"
description: "Los seis módulos de Your Library, qué hace cada uno y el tipo por el que empezar."
keywords: "módulos de Your Library, funciones de utilidad en Rust, fechas, hashing, registros, códigos QR, números aleatorios"
eyebrow: "Funciones"
headline: "Seis módulos, una tarea cada uno"
lead: "Cada módulo de Your Library funciona por sí solo. Importe el que necesite y deje fuera el resto."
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
nav_functions: "true"
alt_en: "/functions/"
en_current: ""
alt_de: "/de/functions/"
de_current: ""
alt_es: "/es/functions/"
es_current: " aria-current=\"true\""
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
software_description: "Una biblioteca de Rust con pequeñas funciones de utilidad para fechas, hashing, registros, códigos QR y números aleatorios."
package_label: "Paquete"
---
## Módulos

| Módulo | Qué hace | Empiece por |
| --- | --- | --- |
| `date` | Analizar, validar y formatear fechas y horas | `DateTime` |
| `hash` | Calcular y verificar hashes de contraseñas | `Hash` |
| `qr` | Códigos QR en PNG o SVG | `QrCode` |
| `log` | Registros de la aplicación en varios formatos | `Logger` |
| `random` | Números pseudoaleatorios rápidos | `Random` |
| `common` | Constantes matemáticas y otras constantes comunes | `constants` |

## Elegir módulos

Cada módulo es un indicador de característica. Desactive los valores por
defecto y enumere los que use:

```toml
[dependencies]
your-library = { version = "1", default-features = false, features = ["date", "qr"] }
```

## Dos advertencias

- **Números aleatorios.** El módulo `random` es rápido, pero no es
  criptográficamente seguro. No lo use para claves, tokens ni contraseñas.
- **Hashing.** Guarde las contraseñas con el hashing de contraseñas del
  módulo `hash` (por ejemplo Argon2), nunca solo con un resumen rápido
  como SHA-256.
