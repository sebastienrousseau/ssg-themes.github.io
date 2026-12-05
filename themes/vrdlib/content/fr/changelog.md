---
name: "vrd"
short_name: "vrd"
title: "Historique : les versions de vrd jusqu'à 0.0.15 | vrd"
description: "Ce qui a changé dans les dernières versions de vrd, de la réécriture Xoshiro256++ en 0.0.10 jusqu'à 0.0.15, avec des liens vers l'historique complet."
keywords: "historique vrd, versions vrd, vrd 0.0.15, vrd 0.0.12, vrd 0.0.11, vrd 0.0.10"
author: "Sebastien Rousseau"
date: "2026-12-04"
news_publication_date: "2026-12-04"
layout: "page"
language: "fr-FR"
translation_key: "changelog"
schema: "page"
changefreq: "monthly"
eyebrow: "Historique"
headline: "Les versions de vrd jusqu'au 1er décembre 2026"
lead: "Les dernières versions, résumées à partir du CHANGELOG.md du projet, datées d'après crates.io et GitHub."
---
## 0.0.15, 1er décembre 2026

- La version minimale de Rust est 1.89 (1.70 dans le manifeste auparavant ;
  rand 0.10 exigeait déjà 1.85). Aucun changement d'API, et la sortie pour
  une graine donnée est la même qu'en 0.0.12.
- `chacha20` quitte la version 0.10.0 retirée pour 0.10.2, et `rand` passe
  à 0.10.4.
- Les signalements de sécurité passent d'abord par le signalement privé de
  vulnérabilités de GitHub.
- Première version sur crates.io depuis 0.0.12 : elle reprend aussi les mises
  à jour de dépendances de 0.0.13 et 0.0.14.

## 0.0.14, 11 octobre 2026 (GitHub seulement)

- Mise à jour de dépendance : `rand` 0.10.3. Non publiée sur crates.io.

## 0.0.13 (non publiée)

- Mises à jour de sécurité des dépendances transitives `anyhow` et
  `crossbeam-epoch`. Consignées dans le CHANGELOG ; il n'y a ni étiquette ni
  version sur crates.io.

## 0.0.12, 28 mai 2026

- Aucun changement d'API. Chaque élément public est documenté, ce
  qu'impose `#![deny(missing_docs)]`, et les éléments privés ont aussi des
  commentaires de documentation.
- Six cibles de fuzzing, des modèles d'empaquetage et une documentation
  détaillée dans `doc/` : architecture, tests, politiques, guide utilisateur
  et guides de migration.

## 0.0.11, 28 mai 2026

- Nouveaux backends et fonctionnalités : PCG32 et PCG64 (`pcg`), ChaCha20
  (`crypto`), suites de Halton, de Sobol et de Van der Corput
  (`quasirandom`), remplissages d'octets SIMD (`simd`), le trait
  `Distribution<T>`, `Random::split()` et `Random::fill_array`.
- `normal()` utilise la méthode Ziggurat, environ quatre fois plus rapide,
  et sa sortie change pour une graine donnée.
- `Random` ne dérive plus `Eq`, `Hash`, `Ord` ni `PartialOrd`.

## 0.0.10, 29 avril 2026

- Xoshiro256++ devient le générateur par défaut.
- `no_std` sans allocateur, vérifié en CI sur Cortex-M et WebAssembly.
- Les traits de rand 0.10, des intervalles sans biais, des flottants sur 24
  et 53 bits, des UUID, des jetons hexadécimaux et base64, et des
  adaptateurs d'itérateurs.
- La fonctionnalité `logging` et les fonctions de sérialisation sont
  supprimées.

## Où est l'historique complet ?

Chaque changement figure dans
[CHANGELOG.md](https://github.com/sebastienrousseau/vrd/blob/main/CHANGELOG.md),
et les versions sont sur
[GitHub](https://github.com/sebastienrousseau/vrd/releases) et
[crates.io](https://crates.io/crates/vrd/versions).
