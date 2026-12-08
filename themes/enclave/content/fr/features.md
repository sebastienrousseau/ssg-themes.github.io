---
name: "Your library"
short_name: "Your library"
title: "Fonctionnalités | Your library"
description: "Ce que fait Your library : encapsulation de clé ML-KEM, tests à réponse connue, arithmétique en temps constant, aucun code unsafe, traitement des secrets, WebAssembly et no_std."
keywords: "ML-KEM, FIPS 203, temps constant, no_std, WebAssembly"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Fonctionnalités"
headline: "Ce que fait Your library"
lead: "Chaque section décrit une propriété de la bibliothèque, et la façon dont elle est vérifiée."
nav_features: "true"
brand_name: "Your library"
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
licence_note: "Your library est un logiciel libre sous licence MIT."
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
## Encapsulation de clé ML-KEM

ML-KEM-512, ML-KEM-768 et ML-KEM-1024 implémentent chacun un trait
`KemCore`, si bien que le code écrit pour un jeu de paramètres fonctionne
avec les autres. Clés et chiffrés sont des types distincts : on ne peut pas
passer un chiffré là où une clé est attendue.

## Tests à réponse connue

La génération de clés, l'encapsulation et la décapsulation sont comparées
octet par octet aux vecteurs de test publiés pour FIPS 203, pour les trois
jeux de paramètres, à chaque modification.

## Arithmétique en temps constant

Aucun branchement, aucune consultation de table, aucune division ni aucun
reste ne dépend d'une valeur secrète. Un contrôle en intégration continue
fait échouer la compilation si l'un d'eux apparaît.

## Aucun code unsafe

La bibliothèque se compile avec `#![forbid(unsafe_code)]`, qu'aucun
attribut plus bas ne peut lever.

## Secrets effacés à la libération

Les clés de décapsulation et les secrets partagés ne peuvent pas être
copiés, sont écrasés à leur libération et s'affichent comme `[REDACTED]`
dans les journaux et les paniques.

## WebAssembly et no_std

Sans les fonctionnalités par défaut, le cœur se compile sans la
bibliothèque standard. Une crate de liaisons distincte encapsule ML-KEM-768
pour les navigateurs et les environnements JavaScript.
