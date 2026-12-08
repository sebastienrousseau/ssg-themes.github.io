---
name: "Your library"
short_name: "Your library"
title: "Guide de migration | Your library"
description: "Comment passer à Your library depuis une autre bibliothèque de nombres aléatoires, et d'une version à l'autre."
keywords: "migration, nombres aléatoires, mise à jour"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "migration"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "Passer à Your library"
lead: "La plupart des appels se transposent un pour un."
nav_migration: "true"
brand_name: "Your library"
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
licence_note: "Your library est un logiciel libre sous licence MIT."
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
## Depuis une autre bibliothèque de nombres aléatoires

| Ailleurs | Your library |
| :--- | :--- |
| Un générateur propre au fil | `Random::new()` |
| Un générateur amorcé | `Random::from_u64_seed(seed)` |
| Une valeur dans un intervalle | `rng.int(low, high)` |
| Un flottant dans [0, 1) | `rng.double()` |

Les suites de bibliothèques différentes diffèrent même avec la même graine :
régénérez les valeurs attendues que vous avez enregistrées.

## De la 1.0 à la 1.1

Les entiers bornés sont désormais sans biais, ce qui change la suite
obtenue pour une graine donnée. Régénérez les tests d'instantanés après la
mise à jour.

## Avant de mettre à jour

Lisez le [journal des modifications](/fr/changelog/) de la version visée.
