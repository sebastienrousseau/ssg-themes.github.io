---
name: "Mini Functions"
short_name: "Mini Functions"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "index"
language: "fr-FR"
translation_key: "index"
schema: "page"
changefreq: "monthly"
title: "Mini Functions : fonctions utilitaires pour Rust"
description: "Mini Functions est une bibliothèque Rust de fonctions utilitaires et d'enveloppe. La 0.0.13 est la dernière version ; voici les crates à utiliser."
keywords: "mini-functions, Rust, fonctions utilitaires, fonctions d'enveloppe, obsolète, cmn, dtt, hsh, qrc, rlg, vrd"
eyebrow: "Bibliothèque Rust, dernière version 0.0.13"
headline: "Fonctions utilitaires et d'enveloppe pour Rust"
lead: "Mini Functions réunissait dates, hachage, journalisation, codes QR, nombres aléatoires et claims JSON Web Token dans un seul crate. Elle est désormais obsolète, et chaque partie continue dans un crate que vous pouvez utiliser directement."
crates_label: "Construite sur ces crates"
features_eyebrow: "L'essentiel"
features_title: "Un crate désormais retiré"
features_lead: "La version 0.0.13 est la dernière de mini-functions. Voici ce que cela signifie pour le code qui en dépend."
feature_one_title: "Obsolète et non maintenue"
feature_one_text: "La 0.0.13 est la dernière version. Elle ne recevra plus aucune correction, y compris de sécurité."
feature_two_title: "Passez aux crates sous-jacents"
feature_two_text: "La plupart des modules réexportent un crate plus petit : cmn, dtt, hsh, qrc, rlg et vrd. Dépendez-en directement."
feature_three_title: "Documentée sur docs.rs"
feature_three_text: "La référence de l'API de chaque version publiée reste sur docs.rs, générée à partir du code source."
feature_four_title: "Open source"
feature_four_text: "Le code reste sur GitHub, sous Apache License 2.0 ou licence MIT, au choix."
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
nav_home: "true"
alt_en: "/"
en_current: ""
alt_de: "/de/"
de_current: ""
alt_es: "/es/"
es_current: ""
alt_fr: "/fr/"
fr_current: " aria-current=\"true\""
---
## Faut-il encore utiliser Mini Functions ?

Pas pour du code nouveau. La version 0.0.13, publiée le 7 novembre 2026,
est la dernière de `mini-functions`. Elle compile avec Rust 1.89 ou plus
récent et ne sera plus mise à jour, pas même pour des correctifs de
sécurité.

Le code qui en dépend déjà continue de compiler. Pour continuer à recevoir
des correctifs, remplacez chaque module par le crate qu'il enveloppe : la
[page des fonctions](/fr/functions/) les présente côte à côte.

> **N'utilisez pas `cjwt::JWT::validate`**, que `mini-functions` réexporte. Cette fonction n'a jamais vérifié de jeton : un jeton correctement signé était toujours rejeté, et un jeton ne contenant qu'un point provoquait un panic. En 0.0.13, elle renvoie toujours une erreur. Utilisez plutôt le crate [`jsonwebtoken`](https://crates.io/crates/jsonwebtoken).

## Où trouver la documentation ?

La référence de l'API est sur [docs.rs](https://docs.rs/mini-functions),
le README et les exemples dans le
[dépôt GitHub](https://github.com/sebastienrousseau/mini-functions).
