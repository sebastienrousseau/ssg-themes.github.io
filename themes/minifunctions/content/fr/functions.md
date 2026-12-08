---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "functions"
schema: "page"
changefreq: "monthly"
title: "Fonctions et leurs remplaçants | Mini Functions"
description: "Les dix modules de mini-functions 0.0.13, le crate que chacun réexporte et le crate à utiliser maintenant que la bibliothèque est obsolète."
keywords: "modules mini-functions, crates Rust, cmn, dtt, hsh, qrc, rlg, vrd, jsonwebtoken, md-5, migration"
eyebrow: "Fonctions"
headline: "Dix modules et leurs remplaçants"
lead: "Chaque module de mini-functions réexporte un autre crate. Dépendez directement de ce crate et votre code continue de fonctionner, avec les mises à jour."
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
nav_functions: "true"
alt_en: "/functions/"
en_current: ""
alt_de: "/de/functions/"
de_current: ""
alt_es: "/es/functions/"
es_current: ""
alt_fr: "/fr/functions/"
fr_current: " aria-current=\"true\""
---
## Modules de la 0.0.13

| Module | Rôle | Réexporte | À utiliser |
| --- | --- | --- | --- |
| `claims` | Claims JSON Web Token | `cclm` | [`jsonwebtoken`](https://crates.io/crates/jsonwebtoken) |
| `common` | Constantes mathématiques et cryptographiques | `cmn` | [`cmn`](https://crates.io/crates/cmn) |
| `date` | Analyser, valider et formater dates et heures | `dtt` | [`dtt`](https://crates.io/crates/dtt) |
| `errors` | Types d'erreur | `idk` | Aucun remplaçant désigné |
| `hash` | Hachage et vérification de mots de passe | `hsh` | [`hsh`](https://crates.io/crates/hsh) |
| `jwt` | JSON Web Tokens | `cjwt` | [`jsonwebtoken`](https://crates.io/crates/jsonwebtoken) |
| `logs` | Journaux d'application en plusieurs formats | `rlg` | [`rlg`](https://crates.io/crates/rlg) |
| `md5` | Empreintes MD5 | `mdg` | [`md-5`](https://crates.io/crates/md-5) |
| `qr` | Codes QR en PNG ou SVG | `qrc` | [`qrc`](https://crates.io/crates/qrc) |
| `random` | Nombres aléatoires (Mersenne Twister) | `vrd` | [`vrd`](https://crates.io/crates/vrd) |

`cclm`, `cjwt`, `idk` et `mdg` vivent dans le dépôt de mini-functions et
s'arrêtent avec lui. Les six autres sont des crates indépendants, avec
leurs propres versions.

## Migrer un module

Changez la dépendance, puis le chemin d'import. Pour les dates :

```shell
cargo remove mini-functions
cargo add dtt
```

```rust
// Avant
use mini_functions::date::DateTime;
// Après
use dtt::DateTime;
```

C'est le même type : le reste du code ne change pas.

## Deux mises en garde

- **Nombres aléatoires.** `vrd` utilise le Mersenne Twister, qui n'est pas
  un générateur cryptographiquement sûr. Ne l'utilisez pas pour des clés,
  des jetons ou des mots de passe.
- **MD5.** MD5 est cassé en tant que hachage de sécurité. Réservez-le aux
  sommes de contrôle et à la compatibilité avec d'anciens systèmes.
