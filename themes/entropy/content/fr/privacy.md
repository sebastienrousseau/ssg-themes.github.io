---
name: "Entropy"
short_name: "Entropy"
title: "Confidentialité du site et de la bibliothèque | Entropy"
description: "Le site d'Entropy ne garde que votre choix de thème, transmet un message de contact à son service de formulaires, et la bibliothèque n'utilise jamais le réseau."
keywords: "confidentialité, politique de confidentialité"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "privacy"
schema: "page"
changefreq: "monthly"
eyebrow: "Confidentialité"
headline: "Ce qu'Entropy collecte, sur le site et dans votre code"
lead: "Un réglage du navigateur sur le site, un message seulement si vous en envoyez un, et rien du tout côté bibliothèque."
brand_name: "Entropy"
brand_id: "your-library"
product_description: "Un exemple de bibliothèque de nombres aléatoires : un générateur par défaut rapide, des moteurs optionnels dont un cryptographiquement sûr, des lois de probabilité et des suites quasi aléatoires."
product_os: "Linux, macOS, Windows"
product_language: "Rust"
product_license: "[\"https://opensource.org/licenses/MIT\"]"
repo_url: "https://example.com/your-library/source/"
repo_label: "Code source"
package_url: "https://example.com/your-library/download/"
package_label: "Télécharger"
api_docs_url: "https://example.com/your-library/api/"
api_docs_label: "Référence de l'API"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
licence_note: "Entropy est un logiciel libre sous licence MIT."
form_origin: "https://example.com"
nav_feature_1_anchor: "a-fast-default-generator"
nav_feature_1_title: "Un défaut rapide"
nav_feature_1_desc: "Un petit état, amorcé par le système d'exploitation."
nav_feature_2_anchor: "choosing-a-backend"
nav_feature_2_title: "Plusieurs moteurs"
nav_feature_2_desc: "Rapide, compact ou cryptographiquement sûr."
nav_feature_3_anchor: "reproducible-sequences"
nav_feature_3_title: "Suites reproductibles"
nav_feature_3_desc: "Graines, instantanés et flux séparés."
nav_feature_4_anchor: "no-std-and-webassembly"
nav_feature_4_title: "no_std et WebAssembly"
nav_feature_4_desc: "Compilations embarquées et wasm32 vérifiées en CI."
nav_start_desc: "Ajoutez la bibliothèque et tirez un premier nombre."
nav_guide_desc: "Méthodes, moteurs et options de compilation."
nav_migration_desc: "Venir d'une autre bibliothèque de nombres aléatoires."
nav_performance_desc: "Chronométrer chaque moteur sur votre matériel."
footer_feature_1_anchor: "a-fast-default-generator"
footer_feature_1_label: "Générateur par défaut"
footer_feature_2_anchor: "choosing-a-backend"
footer_feature_2_label: "Moteurs"
footer_feature_3_anchor: "distributions"
footer_feature_3_label: "Lois de probabilité"
footer_feature_4_anchor: "reproducible-sequences"
footer_feature_4_label: "Suites reproductibles"
footer_feature_5_anchor: "quasi-random-sequences"
footer_feature_5_label: "Suites quasi aléatoires"
footer_feature_6_anchor: "no-std-and-webassembly"
footer_feature_6_label: "no_std et WebAssembly"
---
## Dans votre navigateur

Le site retient votre choix de thème clair, sombre ou système, dans le
stockage local, pour que la page suivante s'y accorde. Il ne dépose aucun
cookie et ne charge aucune mesure d'audience.

## Chez l'hébergeur

Les fichiers statiques sont servis par un hébergeur, qui traite les données
techniques de toute requête, comme votre adresse IP.

## Quand vous nous écrivez

Le formulaire transmet votre nom, votre adresse e-mail et votre message au
service de formulaires du site, et les mainteneurs ne s'en servent que pour
répondre.

## Dans votre programme

Entropy ne fait aucune requête réseau. Quand elle prend sa graine auprès du
système, elle interroge la source d'entropie locale, et rien de ce qu'elle
produit ne quitte votre processus sans que votre code l'envoie.
