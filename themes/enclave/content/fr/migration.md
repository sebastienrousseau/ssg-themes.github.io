---
name: "Enclave"
short_name: "Enclave"
title: "Mettre à jour ou changer de bibliothèque ML-KEM | Enclave"
description: "Ce qui change d'Enclave 1.0 à 1.1, et comment quitter une autre bibliothèque ML-KEM en gardant des clés et des chiffrés conformes à FIPS 203."
keywords: "migration, mise à jour, changements incompatibles"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "migration"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "Passer à une nouvelle version d'Enclave"
lead: "Les encodages des clés et des chiffrés sont fixés par FIPS 203 : une mise à jour change le code, jamais les clés stockées."
nav_migration: "true"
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
## De 1.0 à 1.1

Aucune modification de code n'est nécessaire. ML-KEM-1024 est désormais
disponible, et les clés de décapsulation s'affichent `[REDACTED]` dans la
sortie de débogage. Si un test comparait cette sortie, mettez-le à jour.

## Depuis une autre bibliothèque ML-KEM

Les clés et les chiffrés utilisent les encodages de FIPS 203 : les clés
existantes se chargent telles quelles. Faites correspondre les trois
appels :

| Opération | Enclave |
| :--- | :--- |
| Génération de clés | `generate` |
| Encapsulation | `encapsulate` |
| Décapsulation | `decapsulate` |

Vérifiez que la sortie de l'autre bibliothèque respectait les vecteurs de
test de FIPS 203 avant de vous fier à ses clés stockées.

## Avant chaque mise à jour

Lisez l'[historique des versions](/fr/changelog/) pour chaque version entre
la vôtre et la nouvelle.
