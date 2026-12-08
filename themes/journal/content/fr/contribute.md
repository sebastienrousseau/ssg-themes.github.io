---
name: "rlg"
short_name: "rlg"
title: "Contribuer à rlg : installation, contrôles, commits | rlg"
description: "Comment contribuer à rlg : l'environnement de développement, les contrôles de chaque pull request, les commits signés et la licence des contributions."
keywords: "contribuer à rlg, pull request rlg, guide de contribution rlg"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "contribute"
schema: "page"
changefreq: "monthly"
eyebrow: "Contribuer"
headline: "Contribuer à rlg"
lead: "Un résumé du guide de contribution du projet ; le guide du dépôt fait référence."
---
## Installation

```bash
git clone https://github.com/sebastienrousseau/rlg.git
cd rlg
cargo check --all-features
```

rlg cible Rust 1.89.0 et l'édition 2024. Sous macOS, lancez les tests
d'intégration avec `RLG_FALLBACK_STDOUT=1` pour éviter l'appel à `os_log`.

## Ce que passe chaque pull request

```bash
cargo fmt --check
cargo clippy --all-features --tests --benches -- -D warnings
cargo test --all-features
```

`make verify` exécute tout ce que la CI exécute sur une pull request.

- Un changement de comportement arrive avec ses tests dans la même pull
  request, et une correction de bogue avec un test qui échoue sans elle. La
  couverture de lignes reste à 95 % ou plus.
- Les modifications du moteur passent aussi sous Miri et Loom ; les
  analyseurs d'entrées non fiables ont des cibles de fuzzing ; une nouvelle
  dépendance doit passer `cargo vet`.
- Les fonctions de production restent sous les plafonds de complexité :
  cyclomatique 10, cognitive 15, difficulté de Halstead 30, 60 lignes, et
  500 lignes par fichier.

## Commits signés et conventions

Chaque commit d'une pull request doit être signé cryptographiquement ; les
commits non signés sont refusés. Les messages de commit suivent
[Conventional Commits](https://www.conventionalcommits.org/), avec des types
comme `feat`, `fix`, `perf`, `docs`, `test` et `ci`. Créez une branche depuis
`main`, par exemple `feat/nom-court`, gardez un seul sujet par commit, et
expliquez pourquoi dans la pull request.

Les problèmes de sécurité passent par le canal privé décrit sur la
[page sécurité](/security/), jamais par un ticket public. Le guide complet,
avec les commandes Miri, Loom, Kani et de fuzzing, est
[CONTRIBUTING.md](https://github.com/sebastienrousseau/rlg/blob/main/CONTRIBUTING.md).

## Licence des contributions

En contribuant, vous acceptez que votre travail soit sous double licence
Apache-2.0 ou MIT, comme le projet.

## Améliorer ce site

Le code source de rustlogs.com se trouve dans le
[dépôt rustlogs.github.io](https://github.com/sebastienrousseau/rustlogs.github.io).
Signalez-y une erreur du site, ou via la [page de contact](/contact/).
