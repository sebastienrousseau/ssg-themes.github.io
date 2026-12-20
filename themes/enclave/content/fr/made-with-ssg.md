---
name: "Enclave"
short_name: "Enclave"
title: "Comment ce site de cryptographie est construit | Enclave"
description: "Le site d'Enclave est généré par Static Site Generator à partir de Markdown, avec une politique de sécurité stricte et Subresource Integrity partout."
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
headline: "La fabrication du site d'Enclave"
lead: "Le site d'une bibliothèque de cryptographie ne doit charger aucun code dont il ne répond pas. Celui-ci est statique, épinglé et vérifié."
brand_name: "Enclave"
brand_id: "your-library"
product_description: "Un exemple de bibliothèque de cryptographie post-quantique qui implémente l'encapsulation de clé ML-KEM (FIPS 203)."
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
licence_note: "Enclave est un logiciel libre sous licence MIT."
form_origin: "https://example.com"
nav_feature_1_anchor: "ml-kem-key-encapsulation"
nav_feature_1_title: "ML-KEM"
nav_feature_1_desc: "Trois jeux de paramètres derrière un seul trait."
nav_feature_2_anchor: "known-answer-tests"
nav_feature_2_title: "Tests à réponse connue"
nav_feature_2_desc: "Vérifiée avec les vecteurs de test publiés."
nav_feature_3_anchor: "constant-time-arithmetic"
nav_feature_3_title: "Canaux auxiliaires temporels"
nav_feature_3_desc: "Ni branchement ni division sur les valeurs secrètes."
nav_feature_4_anchor: "webassembly-and-no-std"
nav_feature_4_title: "WebAssembly"
nav_feature_4_desc: "Des liaisons pour les navigateurs et JavaScript."
nav_start_desc: "Ajoutez la bibliothèque et faites un premier échange de clés."
nav_guide_desc: "Types, jeux de paramètres et options de compilation."
nav_migration_desc: "Passer d'une version de la bibliothèque à une autre."
nav_performance_desc: "Mesurer les temps sur votre matériel."
footer_feature_1_anchor: "ml-kem-key-encapsulation"
footer_feature_1_label: "ML-KEM"
footer_feature_2_anchor: "known-answer-tests"
footer_feature_2_label: "Tests à réponse connue"
footer_feature_3_anchor: "constant-time-arithmetic"
footer_feature_3_label: "Canaux auxiliaires temporels"
footer_feature_4_anchor: "no-unsafe-code"
footer_feature_4_label: "Aucun code unsafe"
footer_feature_5_anchor: "secrets-wiped-on-drop"
footer_feature_5_label: "Secrets effacés"
footer_feature_6_anchor: "webassembly-and-no-std"
footer_feature_6_label: "WebAssembly"
---
## Les outils

Les pages sont des fichiers Markdown mis en forme par
[Static Site Generator](https://static-site-generator.com/) (SSG), un
générateur libre écrit en Rust, avec le thème Enclave. L'intégration
continue génère et déploie chaque modification ; les fichiers produits ne
sont pas gardés dans le dépôt.

## Ce qui protège les pages

Chaque script et chaque feuille de style chargés portent une empreinte
Subresource Integrity, et une politique de sécurité du contenu limite
l'origine des ressources. La génération échoue si une empreinte ne
correspond plus à son fichier.

## Les autres contrôles

La génération vérifie aussi le contraste des couleurs, les données
structurées, les liens, les métadonnées et l'accessibilité avec le contrôle
qualité et l'audit du générateur. Un contrôle en échec bloque le
déploiement.

## Réutiliser le thème

Enclave fait partie de la
[galerie de thèmes SSG](https://themes.static-site-generator.com/).
Remplacez la bibliothèque d'exemple par la vôtre pour l'utiliser.
