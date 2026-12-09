---
name: "Your library"
short_name: "Your library"
title: "Fonctionnalités | Your library"
description: "Ce que fait Your library : un générateur par défaut rapide, plusieurs moteurs, des suites reproductibles, des lois de probabilité, des suites quasi aléatoires, no_std et WebAssembly."
keywords: "générateur de nombres aléatoires, moteurs, lois de probabilité, quasi aléatoire, no_std"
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
lead: "Chaque section présente une partie de la bibliothèque et quand l'utiliser."
nav_features: "true"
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
## Un générateur par défaut rapide

`Random::new()` amorce un générateur Xoshiro256++, 32 octets d'état, à
partir du système d'exploitation. Les entiers bornés utilisent
l'échantillonnage par rejet et sont donc sans biais, et les flottants
utilisent tous les bits de la mantisse.

## Choisir un moteur

| Moteur | Option | État | À utiliser pour |
| :--- | :--- | ---: | :--- |
| Xoshiro256++ | par défaut | 32 o | Simulations, jeux, échantillonnage, tests |
| PCG32, PCG64 | `pcg` | 16 o, 32 o | Mémoire comptée |
| ChaCha20 | `crypto` | plus grand | Jetons, clés, tout ce qui est secret |

## Lois de probabilité

Les lois uniforme, normale, exponentielle et de Poisson sont incluses. Le
trait `Distribution` permet d'ajouter les vôtres.

## Suites reproductibles

Amorcez un générateur avec `from_u64_seed` : il produit la même suite à
chaque exécution et sur chaque plateforme. Enregistrez son état avec serde,
ou détachez-en un flux indépendant pour un autre fil.

## Suites quasi aléatoires

Les suites de Halton, Sobol et Van der Corput couvrent un espace plus
uniformément que des points aléatoires, ce qui accélère l'intégration de
Monte-Carlo.

## no_std et WebAssembly

Sans les fonctionnalités par défaut, le cœur se compile sans la
bibliothèque standard ni allocateur, pour les cibles embarquées et wasm32.
