---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "es-ES"
translation_key: "functions"
schema: "page"
changefreq: "monthly"
title: "Funciones y sus sustitutos | Mini Functions"
description: "Los diez módulos de mini-functions 0.0.13, el crate que reexporta cada uno y el crate del que depender ahora que la biblioteca está obsoleta."
keywords: "módulos de mini-functions, crates de Rust, cmn, dtt, hsh, qrc, rlg, vrd, jsonwebtoken, md-5, migración"
eyebrow: "Funciones"
headline: "Diez módulos y sus sustitutos"
lead: "Cada módulo de mini-functions reexporta otro crate. Dependa de ese crate directamente y su código seguirá funcionando, con actualizaciones."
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
nav_functions: "true"
alt_en: "/functions/"
en_current: ""
alt_de: "/de/functions/"
de_current: ""
alt_es: "/es/functions/"
es_current: " aria-current=\"true\""
alt_fr: "/fr/functions/"
fr_current: ""
---
## Módulos de la 0.0.13

| Módulo | Qué hace | Reexporta | Use en su lugar |
| --- | --- | --- | --- |
| `claims` | Claims de JSON Web Token | `cclm` | [`jsonwebtoken`](https://crates.io/crates/jsonwebtoken) |
| `common` | Constantes matemáticas y criptográficas | `cmn` | [`cmn`](https://crates.io/crates/cmn) |
| `date` | Analizar, validar y formatear fechas y horas | `dtt` | [`dtt`](https://crates.io/crates/dtt) |
| `errors` | Tipos de error | `idk` | Sin sustituto indicado |
| `hash` | Hash y verificación de contraseñas | `hsh` | [`hsh`](https://crates.io/crates/hsh) |
| `jwt` | JSON Web Tokens | `cjwt` | [`jsonwebtoken`](https://crates.io/crates/jsonwebtoken) |
| `logs` | Registros de aplicación en varios formatos | `rlg` | [`rlg`](https://crates.io/crates/rlg) |
| `md5` | Resúmenes MD5 | `mdg` | [`md-5`](https://crates.io/crates/md-5) |
| `qr` | Códigos QR en PNG o SVG | `qrc` | [`qrc`](https://crates.io/crates/qrc) |
| `random` | Números aleatorios (Mersenne Twister) | `vrd` | [`vrd`](https://crates.io/crates/vrd) |

`cclm`, `cjwt`, `idk` y `mdg` viven en el repositorio de mini-functions y
terminan con él. Los otros seis son crates independientes con sus propias
versiones.

## Cambiar un módulo

Cambie la dependencia y después la ruta de importación. Para las fechas:

```shell
cargo remove mini-functions
cargo add dtt
```

```rust
// Antes
use mini_functions::date::DateTime;
// Después
use dtt::DateTime;
```

Es el mismo tipo, así que el resto del código no cambia.

## Dos advertencias

- **Números aleatorios.** `vrd` usa el Mersenne Twister, que no es un
  generador criptográficamente seguro. No lo use para claves, tokens ni
  contraseñas.
- **MD5.** MD5 está roto como hash de seguridad. Úselo solo para sumas de
  comprobación y compatibilidad con sistemas antiguos.
