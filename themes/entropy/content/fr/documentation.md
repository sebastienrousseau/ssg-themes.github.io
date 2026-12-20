---
name: "Entropy"
short_name: "Entropy"
title: "Guide de l'API : constructeurs et moteurs | Entropy"
description: "Comment s'articule l'API d'Entropy : les trois constructeurs, les méthodes de tirage de Random, chaque moteur et les options qui les activent."
keywords: "guide de l'API, méthodes, options de compilation, moteurs"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "documentation"
schema: "page"
changefreq: "monthly"
eyebrow: "Guide de l'API"
headline: "Constructeurs, méthodes et moteurs"
lead: "Les constructeurs, méthodes et options entre lesquels choisir, avec la référence complète en fin de page."
nav_docs: "true"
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
## Constructeurs

| Constructeur | Moteur | Graine |
| :--- | :--- | :--- |
| `Random::new()` | Xoshiro256++ | Le système d'exploitation |
| `Random::from_u64_seed(u64)` | Xoshiro256++ | La vôtre |
| `Random::new_secure()` | ChaCha20 | Le système d'exploitation |

## Méthodes

- Nombres : `int`, `uint`, `double`, `float`, `bool`.
- Collections : `choose`, `shuffle`, `sample`.
- Octets et texte : `fill_bytes`, `base64_token`.

## Options de compilation

| Option | Par défaut | Ce qu'elle ajoute |
| :--- | :--- | :--- |
| `std` | Oui | L'amorçage par le système d'exploitation |
| `serde` | Non | Les instantanés de l'état du générateur |
| `pcg` | Non | Les moteurs PCG |
| `crypto` | Non | Le moteur ChaCha20 |
| `quasirandom` | Non | Les suites de Halton, Sobol et Van der Corput |

## Où est la référence complète ?

Dans la [référence de l'API](https://example.com/your-library/api/).
