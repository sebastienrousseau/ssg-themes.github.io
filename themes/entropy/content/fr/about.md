---
name: "Entropy"
short_name: "Entropy"
title: "Qui maintient la bibliothèque de hasard | Entropy"
description: "Qui écrit Entropy, l'exemple de bibliothèque de nombres aléatoires pour Rust, ce que ses versions promettent sur les suites à graine fixe."
keywords: "à propos, bibliothèque de nombres aléatoires, mainteneurs"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "about"
schema: "page"
changefreq: "monthly"
eyebrow: "À propos"
headline: "L'équipe et les engagements d'Entropy"
lead: "Une bibliothèque de nombres aléatoires pour Rust, maintenue en public, avec une règle de version pensée pour les suites reproductibles."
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
## Qui maintient Entropy ?

Les mainteneurs d'Example Co, une entreprise fictive qui tient lieu
d'équipe réelle dans cet exemple, relisent et publient Entropy. Des
contributeurs extérieurs ajoutent des moteurs, des lois de probabilité et
des corrections, et le dépôt les cite tous.

## Où trouver quoi ?

- Le code, écrit en Rust et publié sous licence MIT, se trouve dans le
  [dépôt du code source d'Entropy](https://example.com/your-library/source/).
- Chaque type et chaque méthode publics sont décrits dans la
  [référence de l'API d'Entropy](https://example.com/your-library/api/).
- Les questions passent par la [page contact](/fr/contact/) ; les faiblesses
  du moteur sûr, par la [page sécurité](/fr/security/).

## Que promet un numéro de version ?

Entropy suit le versionnage sémantique, avec une règle de plus : tout
changement des nombres produits par une graine donnée figure dans
l'[historique des versions](/fr/changelog/) et dans le
[guide de migration](/fr/migration/), même si l'API ne change pas. Les
valeurs attendues de vos tests ne cassent jamais sans prévenir.
