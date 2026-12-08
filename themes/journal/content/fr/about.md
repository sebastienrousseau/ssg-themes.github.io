---
name: "rlg"
short_name: "rlg"
title: "À propos de rlg et de son auteur | rlg"
description: "Qui développe rlg, et les faits sur le projet : ses crates, sa licence, sa version minimale de Rust, sa dernière version et sa politique de sécurité."
keywords: "auteur rlg, sebastien rousseau, RustLogs, licence rlg, versions rlg"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "about"
schema: "page"
changefreq: "monthly"
eyebrow: "À propos"
headline: "À propos de rlg"
lead: "rlg est un projet libre de Sebastien Rousseau, publié sous le nom RustLogs."
---
## Qui développe rlg ?

rlg est écrit et maintenu par
[Sebastien Rousseau](https://sebastienrousseau.com/), présent sur
[GitHub](https://github.com/sebastienrousseau) sous le nom sebastienrousseau.
Le projet est aussi connu sous le nom RustLogs, celui de ce site. La version
0.0.1 a été publiée sur crates.io en février 2023.

## Le projet en bref

| | |
| :--- | :--- |
| **Crates** | `rlg` et dix crates compagnons, toutes sur crates.io |
| **Langage** | Rust, édition 2024 |
| **Version minimale de Rust** | 1.89.0 |
| **Licence** | Apache-2.0 ou MIT, au choix |
| **Dernière version** | [0.0.23](https://crates.io/crates/rlg/0.0.23), 28 novembre 2026 |
| **Code source** | [github.com/sebastienrousseau/rlg](https://github.com/sebastienrousseau/rlg) |
| **Manuel** | [docs.rustlogs.com/manual](https://docs.rustlogs.com/manual/index.html) |
| **Référence de l'API** | [docs.rs/rlg](https://docs.rs/rlg) |
| **Politique de sécurité** | [SECURITY.md](https://github.com/sebastienrousseau/rlg/security/policy) |

## Comment les versions sont-elles numérotées ?

rlg suit le versionnage sémantique et en est à la 0.0.x : selon les règles de
Cargo, chaque version peut donc introduire des changements incompatibles.
Ceux-ci sont marqués **Breaking** dans le CHANGELOG, y compris un changement
des octets qu'un format produit pour un même enregistrement. Les onze crates
sont publiées ensemble, à la même version. Une hausse de la version minimale
de Rust a sa propre entrée dans le CHANGELOG, avec sa raison. Ce site est
publié au même rythme que les crates : rustlogs.com 0.0.23 décrit rlg 0.0.23.
