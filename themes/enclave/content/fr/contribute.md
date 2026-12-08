---
name: "kyberlib"
short_name: "kyberlib"
title: "Contribuer à kyberlib | kyberlib"
description: "Comment contribuer à kyberlib : ouvrir d'abord un ticket, ce qu'exige une pull request, les règles du code cryptographique et la licence des contributions."
keywords: "contribuer à kyberlib, pull request kyberlib, guide de contribution kyberlib"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "contribute"
schema: "page"
changefreq: "monthly"
eyebrow: "Contribuer"
headline: "Contribuer à kyberlib"
lead: "Un résumé du guide de contribution du projet ; le guide du dépôt fait foi."
---
## Avant d'écrire du code

Ouvrez d'abord un [ticket](https://github.com/sebastienrousseau/kyberlib/issues).
kyberlib est une bibliothèque cryptographique : les modifications y sont
soumises à une exigence plus élevée et à une relecture plus longue que dans la
plupart des crates, et les ajouts à l'API sont souvent refusés. Les bogues de
sécurité passent par le
[signalement privé de vulnérabilités](https://github.com/sebastienrousseau/kyberlib/security/advisories/new)
de GitHub, jamais par un ticket public.

## Ce que chaque pull request doit contenir

- Une branche nommée selon son type, comme `feat/...`, `fix/...` ou
  `docs/...`.
- Des Conventional Commits : `<type>(<scope>): <subject>`, à l'impératif, avec
  le corps limité à 72 caractères par ligne.
- Un test pour chaque changement de comportement, dans la même pull request.
- Un build vert sur Rust 1.89 comme sur la version stable.
- `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo doc` et
  `cargo deny check` sans erreur.
- Pour un changement incompatible, une entrée dans le CHANGELOG et un
  enregistrement de décision d'architecture sous `docs/adr/`.

## Règles du code cryptographique

Elles priment sur le guide de style Rust général en cas de désaccord :

1. Aucun `/` ni `%` sur des entiers dérivés de secrets ; utilisez la réduction
   de Barrett ou de Montgomery.
2. Aucun branchement qui dépende de données secrètes ; utilisez les fonctions
   en temps constant `verify` et `cmov`.
3. Aucune allocation dans le chemin critique : la crate doit se compiler en
   `no_std` avec `alloc`.
4. Les types publics qui contiennent des secrets ne sont pas `Copy`, sont
   `ZeroizeOnDrop` et masquent leur sortie `Debug`.
5. Pas d'`unsafe` : la crate principale est `#![forbid(unsafe_code)]` dans
   tous les builds, et le SIMD viendra du backend libcrux, pas d'intrinsèques
   écrites à la main.

Les modifications des chemins cryptographiques exigent aussi les vecteurs ACVP
du NIST, une passe Miri et une session de fuzzing ; les commandes se trouvent
dans le
[guide de contribution](https://github.com/sebastienrousseau/kyberlib/blob/main/CONTRIBUTING.md).

## Licence des contributions

En soumettant une contribution, vous acceptez qu'elle soit distribuée sous MIT
et Apache-2.0, comme le projet.

## Améliorer ce site

Le code source de kyberlib.com se trouve dans le
[dépôt kyberlib.github.io](https://github.com/sebastienrousseau/kyberlib.github.io).
Signalez-y une erreur du site, ou passez par la [page contact](/contact/).
