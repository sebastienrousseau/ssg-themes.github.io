---
name: "kyberlib"
short_name: "kyberlib"
title: "Journal des modifications : kyberlib jusqu'à 0.0.18 | kyberlib"
description: "Ce qui a changé dans les versions récentes de kyberlib, du passage à FIPS 203 ML-KEM en 0.0.7 jusqu'à la 0.0.18, avec des liens vers le journal complet."
keywords: "journal des modifications kyberlib, versions kyberlib, kyberlib 0.0.18, kyberlib 0.0.17, kyberlib 0.0.7"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "changelog"
schema: "page"
changefreq: "monthly"
eyebrow: "Journal des modifications"
headline: "Les versions de kyberlib jusqu'au 27 novembre 2026"
lead: "Les versions depuis la 0.0.6, résumées à partir du CHANGELOG.md du projet. La 0.0.8 n'a aucun changement consigné, et les versions 0.0.12 à 0.0.16 n'ont pas été publiées : la 0.0.17 livre leurs changements."
---
## 0.0.18, 27 novembre 2026

- kyberlib ne dépend plus de `zeroize_derive` ni de `syn` : ses
  implémentations de `Zeroize` et `ZeroizeOnDrop` sont écrites dans la crate,
  donc le fichier de verrouillage d'un projet dépendant ne gagne plus de build
  de macro procédurale de `syn` 2 à travers kyberlib. Chaque type secret est
  toujours effacé à la destruction.

## 0.0.17, 27 novembre 2026

La première version publiée depuis la 0.0.11, qui reprend les changements des
versions 0.0.12 à 0.0.16. Plusieurs d'entre eux cassent un build ; le
[guide de migration](/migration/#from-kyberlib-0-0-7-to-0-0-11) liste ce
qu'il faut changer.

- **Sécurité :** kyberlib-pkcs8 ne panique plus sur une clé chiffrée forgée
  ([GHSA-ppxp-qw4c-43c9](https://github.com/sebastienrousseau/kyberlib/security/advisories/GHSA-ppxp-qw4c-43c9),
  gravité faible). Les vulnérabilités se signalent désormais via le
  signalement privé de vulnérabilités de GitHub.
- **Contrôles d'entrée FIPS 203 :** l'encapsulation rejette une clé dont les
  coefficients ne sont pas réduits modulo q, et l'import d'une clé de
  décapsulation effectue le contrôle de hachage (0.0.12).
- **Nouveautés :** la fonctionnalité `fips` exécute ML-KEM dans le module FIPS
  d'AWS-LC ; `KemCore::generate_from_seed` ; les hybrides TLS P-256 et P-384
  et X-Wing dans kyberlib-hybrid ; les fichiers de clés PKCS#8, SPKI et PEM,
  PKCS#8 chiffré compris, dans kyberlib-pkcs8 ;
  `kyberlib::hash::{sha3_256, shake256}`.
- **Changements incompatibles :** les fonctionnalités `kyber512`, `kyber768` et
  `kyber1024` sont supprimées ; `Uake` et `Ake` sont passés dans
  `kyberlib::hazmat::kex` ; les types publics sont `#[non_exhaustive]` ; le
  backend AVX2, les fonctionnalités `avx2` et `nasm` et la crate
  `kyberlib-asm` sont supprimés.
- La CI exécute les 180 vecteurs ACVP du NIST, et la crate principale est
  `#![forbid(unsafe_code)]` dans tous les builds.

## 0.0.11, 26 octobre 2026

- **Sécurité :** formater une clé ou un état d'échange de clés avec `{:?}`
  n'affiche plus d'octets secrets
  ([GHSA-3g97-82p7-9p2w](https://github.com/sebastienrousseau/kyberlib/security/advisories/GHSA-3g97-82p7-9p2w)).
  `Keypair`, `Uake`, `Ake`, les états Keccak et AES 90s, ainsi que `Keys` et
  `Kex` de kyberlib-wasm affichent désormais `[REDACTED <n> bytes]`.
  Remplacez toute clé à long terme qui figure dans des journaux existants.
- `Uake` et `Ake` effacent désormais leurs secrets à la destruction.
- La version minimale de Rust est désormais 1.89 (contre 1.74).
- La fonctionnalité `90s-fixslice` compile de nouveau.
- Les artefacts signés (crate, bundle cosign, CBOM, empreintes) sont joints à
  la page de version unique, intitulée `kyberlib 0.0.11`.

## 0.0.10, 11 octobre 2026

- Mises à jour de dépendances dans tout l'espace de travail, et actions GitHub
  rafraîchies dans la CI et le workflow de publication.
- kyberlib et kyberlib-wasm 0.0.10 publiées sur crates.io, avec la provenance
  de build SLSA pour la crate kyberlib.

## 0.0.9, 3 août 2026

- **Sécurité :** remplacement de la dépendance `atty`, tirée par l'outil de
  mesure du temps constant, par une petite crate de compatibilité fondée sur
  `IsTerminal` de la bibliothèque standard, ce qui retire RUSTSEC-2021-0145 du
  graphe de dépendances.
- `zeroize_derive` épinglé en 1.4.2 pour que le graphe de dépendances
  verrouillé compile toujours avec Rust 1.74.

## 0.0.7, 22 mai 2026

La version qui a fait passer kyberlib à FIPS 203 ML-KEM. Les clés et chiffrés
de la 0.0.6 ne fonctionnent pas avec elle ; voir le
[guide de migration](/migration/).

- Implémente FIPS 203 ML-KEM à la place de CRYSTALS-Kyber Round 3.
- Déclare Rust 1.74 comme version minimale et passe à l'édition 2021.
- Découpe le projet en espace de travail, avec les liaisons WebAssembly dans
  la crate distincte `kyberlib-wasm`.
- `Keypair` n'est plus `Copy`, et le matériel secret est effacé à la
  destruction sans condition.
- Retire la dépendance git envers `commons` et les dépendances inutilisées
  `pqc_core`, `rlg` et `tokio`.
- Chaque élément public est documenté, ce qu'impose `#![deny(missing_docs)]`.

## 0.0.6, 2024

Implémentations de référence et AVX2 de CRYSTALS-Kyber Round 3, validées par
les tests à réponse connue de Round 3, sous double licence MIT et Apache-2.0.

## Où est l'historique complet ?

Chaque changement figure dans le
[CHANGELOG.md](https://github.com/sebastienrousseau/kyberlib/blob/main/CHANGELOG.md),
et les versions sont sur
[GitHub](https://github.com/sebastienrousseau/kyberlib/releases) et
[crates.io](https://crates.io/crates/kyberlib/versions).
