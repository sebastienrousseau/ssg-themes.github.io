---
name: "Entropy"
short_name: "Entropy"
title: "Génération sûre et signalement de failles | Entropy"
description: "Quel générateur d'Entropy convient aux clés et aux jetons, ce que la bibliothèque ne promet pas sur le temps d'exécution, et le signalement privé."
keywords: "sécurité, aléatoire cryptographiquement sûr, signalement de vulnérabilité"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "security"
schema: "page"
changefreq: "monthly"
eyebrow: "Sécurité"
headline: "Utiliser Entropy pour des secrets"
lead: "Les générateurs rapides sont prévisibles par conception. Voici lequel choisir pour les secrets, et comment signaler une faiblesse."
nav_security: "true"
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
## Quel générateur convient aux secrets ?

Uniquement `Random::new_secure()`, disponible avec l'option `crypto`. Il
fait tourner ChaCha20 avec une graine fournie par le système. Xoshiro256++
et PCG passent les tests statistiques, mais qui observe assez de leur sortie
peut prédire la suite : ne les utilisez jamais pour des clés, des jetons ou
des mots de passe.

## Ce qui n'est pas promis

Un temps d'exécution constant. Des méthodes comme l'échantillonnage par
rejet prennent un nombre d'étapes variable : n'utilisez pas Entropy là où la
durée pourrait trahir un secret.

## Signaler une faiblesse

Écrivez à security@example.com plutôt que d'ouvrir un ticket. Vous recevrez
un accusé de réception, et le correctif sort avant que les détails ne
soient publiés.

## Vérifier un téléchargement

Les versions sont signées et incluent une nomenclature logicielle. Vérifiez
la signature avant de dépendre d'une nouvelle version.
