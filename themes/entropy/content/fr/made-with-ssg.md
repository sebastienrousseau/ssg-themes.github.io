---
name: "Entropy"
short_name: "Entropy"
title: "Comment ce site de hasard est construit | Entropy"
description: "Le site d'Entropy est du Markdown transformé en pages statiques par Static Site Generator, avec contrôles de contraste, de liens et de métadonnées."
keywords: "static site generator, ssg, colophon"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "made-with-ssg"
schema: "page"
changefreq: "monthly"
eyebrow: "Colophon"
headline: "Les coulisses du site d'Entropy"
lead: "Des pages en Markdown, un générateur, et un contrôle automatique entre chaque modification et le site en ligne."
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
## Du Markdown aux pages

Chaque page part d'un fichier Markdown.
[Static Site Generator](https://static-site-generator.com/) (SSG), un
générateur libre écrit en Rust, le met en forme avec le thème Entropy. Une
tâche d'intégration continue génère et publie le résultat, et le dossier de
sortie n'est jamais versionné.

## Le contrôle avant publication

On vérifie d'abord le contraste des couleurs du thème. Puis le contrôle
qualité et l'audit du générateur examinent les données structurées, les
liens, les métadonnées, l'accessibilité, la politique de sécurité du
contenu et les empreintes Subresource Integrity. Un seul échec laisse
l'ancien site en ligne.

## Réutiliser Entropy

Le thème est libre : retrouvez-le dans la
[galerie de thèmes SSG](https://themes.static-site-generator.com/) et
remplacez la bibliothèque d'exemple par la vôtre.
