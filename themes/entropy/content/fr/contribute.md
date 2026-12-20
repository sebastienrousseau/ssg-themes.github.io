---
name: "Entropy"
short_name: "Entropy"
title: "Contribuer des moteurs et des lois | Entropy"
description: "Comment contribuer à Entropy : proposer un moteur ou une loi, les contrôles statistiques et de reproductibilité, le style des commits et la licence."
keywords: "contribuer, pull request, logiciel libre"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "contribute"
schema: "page"
changefreq: "monthly"
eyebrow: "Contribuer"
headline: "Enrichir Entropy"
lead: "Nouvelles lois, nouveaux moteurs, documentation et corrections sont bienvenus, avec quelques contrôles qui gardent les suites stables."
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
## Proposez d'abord

Un nouveau moteur ou une nouvelle loi demande un ticket avant tout code.
Indiquez l'article ou l'implémentation de référence suivie, pour que la
relecture puisse comparer les sorties.

## Ce qu'une pull request doit passer

1. Le formatage et l'analyseur ne signalent rien.
2. Les tests unitaires et les exemples de la documentation passent.
3. Un nouveau moteur passe les batteries de tests statistiques.
4. Des tests à graine connue montrent que les suites existantes sont
   inchangées, ou le changement est marqué comme incompatible.
5. Les éléments publics sont documentés.

## Style des commits

Conventional Commits, par exemple `feat(dist): add a gamma distribution`,
avec un sujet à l'impératif de 50 caractères au plus.

## Licence

Tout Entropy, contributions comprises, est sous licence MIT.
