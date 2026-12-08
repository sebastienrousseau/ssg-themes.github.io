---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "about"
schema: "page"
changefreq: "monthly"
title: "À propos de Mini Functions, bibliothèque Rust"
description: "Mini Functions est née en 2022 comme un crate pour les tâches courantes en Rust. Ce qu'elle couvrait, son retrait, et où trouver code et licences."
keywords: "à propos de mini-functions, Sebastien Rousseau, bibliothèque Rust, obsolète, licence"
eyebrow: "À propos"
headline: "À propos de Mini Functions"
lead: "Une bibliothèque Rust de fonctions utilitaires et d'enveloppe, par Sebastien Rousseau, publiée de 2022 à 2026."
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
nav_about: "true"
alt_en: "/about/"
en_current: ""
alt_de: "/de/about/"
de_current: ""
alt_es: "/es/about/"
es_current: ""
alt_fr: "/fr/about/"
fr_current: " aria-current=\"true\""
---
## Ce qu'elle était

Mini Functions regroupait des tâches courantes derrière une seule
dépendance : dates et heures, hachage de mots de passe, journalisation,
codes QR, nombres aléatoires, JSON Web Tokens et leurs claims, empreintes
MD5 et constantes partagées. Chaque module réexportait un crate plus
petit, si bien qu'un seul `use mini_functions::*;` importait tout.

## Où elle en est

En novembre 2026, son auteur a publié la 0.0.13 comme dernière version et
a cessé de maintenir la bibliothèque. La
[page des fonctions](/fr/functions/) indique le crate à utiliser pour
chaque module.

> **N'utilisez pas `cjwt::JWT::validate`**, que `mini-functions` réexporte. Cette fonction n'a jamais vérifié de jeton : un jeton correctement signé était toujours rejeté, et un jeton ne contenant qu'un point provoquait un panic. En 0.0.13, elle renvoie toujours une erreur. Utilisez plutôt le crate [`jsonwebtoken`](https://crates.io/crates/jsonwebtoken).

## Licence

Mini Functions est publiée sous double licence,
[Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) et
[licence MIT](https://opensource.org/licenses/MIT), au choix.

## Ce site

Le site est généré avec [SSG](https://static-site-generator.com/) à partir
du dépôt
[minifunctions.github.io](https://github.com/sebastienrousseau/minifunctions.github.io).
Il ne dépose aucun cookie et n'utilise aucun outil d'analyse.
