---
name: "Entropy"
short_name: "Entropy"
title: "Changer de bibliothèque aléatoire en Rust | Entropy"
description: "Comment les appels courants d'autres bibliothèques aléatoires se traduisent dans Entropy, pourquoi les suites à graine changent, et le passage à 1.1."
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
headline: "Passer à Entropy"
lead: "La plupart des appels ont un équivalent direct ; les nombres produits par une graine, non : prévoyez de régénérer les valeurs attendues."
nav_migration: "true"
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
## Appels équivalents

| Dans une autre bibliothèque | Dans Entropy |
| :--- | :--- |
| Un générateur propre au fil | `Random::new()` |
| Un générateur à graine fixe | `Random::from_u64_seed(seed)` |
| Un entier dans un intervalle | `rng.int(low, high)` |
| Un flottant dans [0, 1) | `rng.double()` |

## Pourquoi mes tests à graine échouent-ils ?

Deux bibliothèques qui reçoivent la même graine produisent des suites
différentes, car leurs algorithmes diffèrent. Régénérez les valeurs
attendues que vos tests conservent, et versionnez-les avec le changement.

## De 1.0 à 1.1

Les entiers bornés sont désormais sans biais : `rng.int` renvoie, pour une
graine donnée, d'autres valeurs qu'en 1.0. Les autres méthodes ne changent
pas. Rafraîchissez les tests d'instantanés qui dépendent d'entiers bornés.

## À chaque mise à jour

Cherchez « graine fixe » dans l'[historique des versions](/fr/changelog/)
avant de passer à une nouvelle version.
