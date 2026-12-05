---
name: "vrd"
short_name: "vrd"
title: "Contribuer à vrd : contrôles et conventions | vrd"
description: "Comment contribuer à vrd : les quatre contrôles de chaque pull request, la couverture de tests, les commits signés, les conventions et la licence des contributions."
keywords: "contribuer à vrd, pull request vrd, guide de contribution vrd"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "contribute"
schema: "page"
changefreq: "monthly"
eyebrow: "Contribuer"
headline: "Contribuer à vrd"
lead: "Un résumé du guide de contribution du projet ; le guide du dépôt fait référence."
---
## Ce que passe chaque pull request

```bash
cargo fmt --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test
cargo build --no-default-features
```

Le guide de contribution recommande aussi `cargo audit`,
`cargo run --example all` pour exécuter tous les exemples, et la
vérification Cortex-M
`cargo check --target thumbv7em-none-eabihf --no-default-features`.

- Un nouveau comportement arrive avec de nouveaux tests dans la même pull
  request, et chaque fichier reste à 98 % de couverture des régions ou plus
  (`cargo llvm-cov`).
- Une nouvelle dépendance doit être justifiée dans la pull request.
- Le corps de la pull request a des sections `## Summary` et `## Test Plan`,
  et le titre reste sous 70 caractères.

## Commits signés et conventions

Signez chaque commit (`git commit -S`). Les messages de commit suivent les
[Conventional Commits](https://www.conventionalcommits.org/), avec `!` pour un
changement incompatible, et chaque commit contient un seul changement
logique. Signalez un bogue par un
[ticket](https://github.com/sebastienrousseau/vrd/issues) avec quelques
lignes qui le reproduisent, la sortie attendue et obtenue, et votre version de
Rust. Les problèmes de sécurité passent par le canal privé décrit sur la
[page sécurité](/security/). Le guide complet est
[CONTRIBUTING.md](https://github.com/sebastienrousseau/vrd/blob/main/CONTRIBUTING.md).

## Licence des contributions

En contribuant, vous acceptez que votre travail soit publié sous double
licence Apache-2.0 ou MIT, comme la crate.

## Améliorer ce site

Le code source de vrdlib.com est dans le
[dépôt vrdlib.github.io](https://github.com/sebastienrousseau/vrdlib.github.io).
Signalez-y une erreur du site, ou passez par la [page de contact](/contact/).
