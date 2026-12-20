---
name: "Enclave"
short_name: "Enclave"
title: "Modèle de menace et signalement de failles | Enclave"
description: "Ce contre quoi Enclave protège, des canaux auxiliaires temporels aux attaques à chiffrés choisis, ce qu'elle ne couvre pas, et le signalement."
keywords: "sécurité, signalement de vulnérabilité, modèle de menace, temps constant"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "security"
schema: "page"
changefreq: "monthly"
eyebrow: "Sécurité"
headline: "Le modèle de sécurité d'Enclave"
lead: "La liste précise de ce que la bibliothèque protège et de ce qu'elle vous laisse, et comment signaler un problème."
nav_security: "true"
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
## Couvert

- Les canaux auxiliaires temporels de la génération de clés, de
  l'encapsulation et de la décapsulation.
- Les attaques à chiffrés choisis, traitées par rejet implicite.
- Les secrets laissés en mémoire après usage.

## Non couvert

- L'analyse de consommation, l'injection de fautes et les autres attaques
  physiques.
- Un générateur aléatoire compromis ou faible fourni par l'appelant.
- La validation FIPS 140-3, qui porte sur un module entier et non sur une
  bibliothèque.

## Signaler une vulnérabilité

Écrivez à security@example.com et n'ouvrez pas de ticket public. Vous
recevrez un accusé de réception, et une version corrigée est publiée avant
que le problème ne soit rendu public.

## Vérifier une version

Chaque version est signée et livrée avec une nomenclature logicielle.
Vérifiez la signature avant de la déployer.
