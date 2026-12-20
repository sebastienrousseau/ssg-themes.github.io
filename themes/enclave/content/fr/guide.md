---
name: "Enclave"
short_name: "Enclave"
title: "Guide de l'API : paramètres, types, options | Enclave"
description: "Comment s'articule l'API d'Enclave : les trois jeux de paramètres ML-KEM et leurs tailles, les types de clés et de chiffrés, et les options."
keywords: "guide de l'API, jeux de paramètres ML-KEM, options de compilation"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "guide"
schema: "page"
changefreq: "monthly"
eyebrow: "Guide de l'API"
headline: "Jeux de paramètres, types de clés et options"
lead: "Les types et les options entre lesquels choisir, avec la référence complète en fin de page."
nav_docs: "true"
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
## Jeux de paramètres

| Jeu de paramètres | Catégorie | Clé publique | Clé secrète | Chiffré |
| :--- | :--- | ---: | ---: | ---: |
| ML-KEM-512 | 1 | 800 | 1 632 | 768 |
| ML-KEM-768 | 3 | 1 184 | 2 400 | 1 088 |
| ML-KEM-1024 | 5 | 1 568 | 3 168 | 1 568 |

Tailles en octets, telles que FIPS 203 les définit. Le secret partagé fait
toujours 32 octets.

## Types

`generate` renvoie une clé de décapsulation et une clé d'encapsulation.
`encapsulate` renvoie un chiffré et un secret partagé. `decapsulate` renvoie
toujours un secret partagé : un chiffré altéré en donne un sans rapport,
comme l'exige FIPS 203.

## Options de compilation

| Option | Par défaut | Ce qu'elle ajoute |
| :--- | :--- | :--- |
| `std` | Oui | Types d'erreur de la bibliothèque standard et source aléatoire du système |
| `alloc` | Oui | Encodages de clés sur le tas |
| `serde` | Non | Sérialisation des clés publiques et des chiffrés |

## Où est la référence complète ?

Dans la [référence de l'API](https://example.com/your-library/api/).
