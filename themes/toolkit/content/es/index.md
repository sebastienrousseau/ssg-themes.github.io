---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "index"
language: "es-ES"
translation_key: "index"
schema: "page"
changefreq: "monthly"
title: "Mini Functions: funciones de utilidad para Rust"
description: "Mini Functions es una biblioteca de Rust con funciones de utilidad y envoltorio. La 0.0.13 es la última versión; este sitio indica qué crates usar."
keywords: "mini-functions, Rust, funciones de utilidad, funciones envoltorio, obsoleta, cmn, dtt, hsh, qrc, rlg, vrd"
eyebrow: "Biblioteca de Rust, última versión 0.0.13"
headline: "Funciones de utilidad y envoltorio para Rust"
lead: "Mini Functions reunía fechas, hashing, registros, códigos QR, números aleatorios y claims de JSON Web Token en un solo crate. Ahora está obsoleta, y cada parte sigue viva en un crate que puede usar directamente."
crates_label: "Construida sobre estos crates"
features_eyebrow: "Lo esencial"
features_title: "Un crate ya retirado"
features_lead: "La versión 0.0.13 es la última de mini-functions. Esto es lo que significa para el código que depende de ella."
feature_one_title: "Obsoleta y sin mantenimiento"
feature_one_text: "La 0.0.13 es la última versión. No recibirá más correcciones, tampoco de seguridad."
feature_two_title: "Pase a los crates de base"
feature_two_text: "La mayoría de los módulos reexportan un crate más pequeño: cmn, dtt, hsh, qrc, rlg y vrd. Dependa de ellos directamente."
feature_three_title: "Documentada en docs.rs"
feature_three_text: "La referencia de la API de cada versión publicada sigue en docs.rs, generada a partir del código."
feature_four_title: "Código abierto"
feature_four_text: "El código sigue en GitHub bajo la Apache License 2.0 o la licencia MIT, a su elección."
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
nav_home: "true"
alt_en: "/"
en_current: ""
alt_de: "/de/"
de_current: ""
alt_es: "/es/"
es_current: " aria-current=\"true\""
alt_fr: "/fr/"
fr_current: ""
---
## ¿Debo seguir usando Mini Functions?

No para código nuevo. La versión 0.0.13, publicada el 7 de noviembre de
2026, es la última de `mini-functions`. Compila con Rust 1.89 o posterior
y no se volverá a actualizar, ni siquiera con correcciones de seguridad.

El código que ya depende de ella sigue compilando. Para seguir recibiendo
correcciones, sustituya cada módulo por el crate que envuelve: la
[página de funciones](/es/functions/) los muestra uno junto a otro.

> **No use `cjwt::JWT::validate`**, que `mini-functions` reexporta. Nunca verificó un token: un token firmado correctamente se rechazaba siempre, y un token con un solo punto provocaba un pánico. En 0.0.13 devuelve siempre un error. Use en su lugar el crate [`jsonwebtoken`](https://crates.io/crates/jsonwebtoken).

## ¿Dónde está la documentación?

La referencia de la API está en [docs.rs](https://docs.rs/mini-functions),
y el README y los ejemplos en el
[repositorio de GitHub](https://github.com/sebastienrousseau/mini-functions).
