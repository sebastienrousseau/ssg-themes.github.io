---
name: "kyberlib"
short_name: "kyberlib"
title: "À propos de kyberlib et de son auteur, Sebastien Rousseau | kyberlib"
description: "Qui développe kyberlib, et les faits sur le projet : ses crates, sa licence, sa version minimale de Rust, sa dernière version et l'emplacement de son code."
keywords: "auteur kyberlib, sebastien rousseau, licence kyberlib, versions kyberlib"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "about"
schema: "page"
changefreq: "monthly"
eyebrow: "À propos"
headline: "À propos de kyberlib"
lead: "kyberlib est un projet libre de Sebastien Rousseau et de ses contributeurs."
---
## Qui développe kyberlib ?

kyberlib est écrit par [Sebastien Rousseau](https://sebastienrousseau.com/)
et ses contributeurs, crédités collectivement sous le nom « The kyberlib
contributors ». Il est présent sur [GitHub](https://github.com/sebastienrousseau)
sous le nom sebastienrousseau. Le premier commit date de novembre 2023, et la
version 0.0.7, en mai 2026, a fait passer la bibliothèque de CRYSTALS-Kyber
Round 3 à FIPS 203 ML-KEM.

## Le projet en bref

| | |
| :--- | :--- |
| **Crates** | `kyberlib` et `kyberlib-wasm` sur crates.io |
| **Langage** | Rust, édition 2021 |
| **Version minimale de Rust** | 1.89 |
| **Licence** | Apache-2.0 ou MIT, au choix |
| **Norme** | FIPS 203 ML-KEM : ML-KEM-512, ML-KEM-768, ML-KEM-1024 |
| **Dernière version** | [0.0.18](https://crates.io/crates/kyberlib/0.0.18), 27 novembre 2026 |
| **Code source** | [github.com/sebastienrousseau/kyberlib](https://github.com/sebastienrousseau/kyberlib) |
| **Référence de l'API** | [docs.rs/kyberlib](https://docs.rs/kyberlib) |
| **Politique de sécurité** | [SECURITY.md](https://github.com/sebastienrousseau/kyberlib/security/policy) |
| **Contact** | La [page contact](/contact/) ; les signalements de sécurité via [GitHub](https://github.com/sebastienrousseau/kyberlib/security/advisories/new) |

## Comment est-il versionné ?

kyberlib est en version antérieure à 1.0 et suit le versionnage sémantique,
avec une nuance : tant que la version est en 0.0.x, c'est le numéro de
correctif qui signale les changements incompatibles, donc passer de 0.0.x à
0.0.(x+1) peut casser votre build. Seule la dernière version reçoit des
correctifs de sécurité. La version 1.0 attend l'audit indépendant décrit sur
la [page sécurité](/security/#has-it-been-audited).
