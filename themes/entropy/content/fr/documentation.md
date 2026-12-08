---
name: "vrd"
short_name: "vrd"
title: "Guide de l'API : méthodes, backends et fonctionnalités | vrd"
description: "Un guide de l'API de vrd : les constructeurs, les méthodes de Random par usage, les backends et la taille de leur état, chaque fonctionnalité Cargo et la référence."
keywords: "api vrd, méthodes Random vrd, fonctionnalités cargo vrd, backends vrd"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "documentation"
schema: "page"
changefreq: "monthly"
eyebrow: "Guide de l'API"
headline: "Comment s'articule l'API de vrd"
lead: "Les constructeurs, méthodes et fonctionnalités entre lesquels choisir, avec la référence complète sur docs.rs."
nav_docs: "true"
---
## Constructeurs

| Constructeur | Backend | Graine |
| :--- | :--- | :--- |
| `Random::new()` | Xoshiro256++ | Le système d'exploitation |
| `Random::from_u64_seed(u64)` | Xoshiro256++ | La vôtre |
| `Random::from_seed([u8; 32])` | Xoshiro256++ | La vôtre |
| `Random::new_mersenne_twister()` | MT19937 | Le système d'exploitation |
| `Random::new_mersenne_twister_with_seed(u32)` | MT19937 | La vôtre |
| `Random::new_pcg32()`, `new_pcg64()` | PCG (fonctionnalité `pcg`) | Le système d'exploitation |
| `Random::new_pcg32_with_seed(..)`, `new_pcg64_with_seed(..)` | PCG (fonctionnalité `pcg`) | La vôtre |
| `Random::new_secure()` | ChaCha20 (fonctionnalité `crypto`) | Le système d'exploitation |
| `Random::from_secure_seed([u8; 32])` | ChaCha20 (fonctionnalité `crypto`) | La vôtre |

## Méthodes par usage

| Usage | Méthodes |
| :--- | :--- |
| Valeurs brutes | `rand` (`u32`), `u64`, `i64`, `bool(p)`, `char` |
| Intervalles, sans biais | `int(low, high)`, `uint(low, high)`, `random_range`, `bounded`, `range` |
| Flottants | `float` (`f32`, 24 bits), `double` et `f64` (`f64`, 53 bits), `uniform(low, high)` |
| Distributions | `normal`, `exponential`, `poisson`, et le trait `Distribution<T>` |
| Tranches | `choose`, `shuffle`, `sample`, `sample_with_replacement`, `rand_slice` |
| Octets et texte | `bytes`, `string`, `fill_array`, `iter_u32`, `iter_u64`, `iter_bytes` |
| Identifiants | `uuid_v4_bytes`, `uuid_v4`, `hex_token`, `base64_token` |
| Flux | `split` (Xoshiro256++ seulement), `backend` |

Les méthodes qui renvoient un `Vec` ou une `String` demandent la
fonctionnalité `alloc`.

## Fonctionnalités Cargo

| Fonctionnalité | Par défaut | Ce qu'elle ajoute |
| :--- | :---: | :--- |
| `std` | oui | L'initialisation par le système d'exploitation ; `std::error::Error` pour les types d'erreur |
| `alloc` | via `std` | `bytes`, `string`, `sample`, `shuffle`, `uuid_v4`, les jetons et le Mersenne Twister |
| `serde` | non | `Serialize` et `Deserialize` pour les types publics, y compris l'état du générateur |
| `simd` | non | Remplissage d'octets sur AArch64 NEON et x86-64 AVX2, avec un flux d'octets différent du chemin scalaire |
| `pcg` | non | Les backends PCG32 et PCG64 |
| `crypto` | non | Le backend ChaCha20 : `new_secure` et `from_secure_seed` |
| `quasirandom` | non | Les suites de Halton, de Sobol et de Van der Corput |
| `crush` | non | Un exemple qui envoie la sortie dans la suite de tests PractRand |

## Erreurs et paniques

L'échantillonnage borné panique quand `low >= high`, et les distributions
paniquent sur des paramètres non finis, avec des messages qui nomment le
paramètre ; ce sont deux erreurs de programmation. `Random::new()` peut
paniquer si le système d'exploitation n'a pas d'entropie à fournir. Les autres
constructeurs n'échouent pas.

## Threads

Un `Random` contient un état modifiable : utilisez-en un par thread, chacun
avec sa propre graine, ou dérivez des flux avec `split()` sur le backend par
défaut.

## Où est la référence complète ?

Chaque élément public est documenté, ce que la crate impose avec
`#![deny(missing_docs)]`. La référence est sur
[docs.rs/vrd](https://docs.rs/vrd), et le dossier
[doc/](https://github.com/sebastienrousseau/vrd/tree/main/doc) du dépôt
contient le guide utilisateur, l'architecture et les politiques.
