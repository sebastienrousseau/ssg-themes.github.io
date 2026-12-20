---
name: "Entropy"
short_name: "Entropy"
title: "Chronométrer chaque moteur aléatoire | Entropy"
description: "Comment chronométrer les moteurs Xoshiro256++, PCG et ChaCha20 d'Entropy sur votre matériel, et pourquoi les tests statistiques comptent autant."
keywords: "mesures de performance, performances, vitesse du générateur"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "benchmarks"
schema: "page"
changefreq: "monthly"
eyebrow: "Performances"
headline: "Chronométrer les moteurs d'Entropy"
lead: "Chaque moteur arbitre autrement entre vitesse, taille d'état et sécurité : mesurez-les sur le matériel visé."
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
## Que tirent les bancs d'essai ?

Des entiers dans un intervalle, des flottants dans [0, 1) et des blocs
d'octets aléatoires, pour chaque moteur : Xoshiro256++, PCG32, PCG64 et
ChaCha20.

## Comment les lancer ?

```sh
cargo bench --all-features
```

`--all-features` compile les moteurs optionnels pour les comparer côte à
côte. Laissez la machine au repos pendant la mesure.

## Le moteur le plus rapide est-il le meilleur ?

Pas à lui seul. La suite de tests soumet la sortie de chaque moteur à des
batteries de tests statistiques reconnues, et un moteur qui en échoue une
n'est pas publié. Pour les secrets, seul ChaCha20 convient, quelle que soit
sa vitesse.

## Où sont les chiffres ?

Pas sur cette page. Les résultats varient avec le processeur et le
compilateur : seuls ceux de votre machine ont un sens.
