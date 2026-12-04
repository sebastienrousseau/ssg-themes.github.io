---
name: "vrd"
short_name: "vrd"
title: "À propos de vrd et de son auteur | vrd"
description: "Qui développe vrd, et les faits sur le projet : sa crate, sa licence, sa version de Rust, sa dernière version et sa politique de sécurité."
keywords: "auteur vrd, sebastien rousseau, licence vrd, versions vrd"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "about"
schema: "page"
changefreq: "monthly"
eyebrow: "À propos"
headline: "À propos de vrd"
lead: "vrd est un projet libre de Sebastien Rousseau et de ses contributeurs."
---
## Qui développe vrd ?

vrd est écrit par [Sebastien Rousseau](https://sebastienrousseau.com/) et
ses contributeurs, crédités sous le nom « The vrd Contributors ». Il est sur
[GitHub](https://github.com/sebastienrousseau) sous le nom sebastienrousseau.
La version 0.0.1 a été publiée sur crates.io en février 2023, et la version
0.0.10, en avril 2026, a remplacé le Mersenne Twister par défaut par
Xoshiro256++.

## Faits sur le projet

| | |
| :--- | :--- |
| **Crate** | `vrd` sur crates.io, avec une petite commande `vrd` |
| **Langage** | Rust, édition 2021 |
| **Version de Rust** | 1.89 ou plus récente, déclarée dans le manifeste depuis 0.0.15 |
| **Licence** | Apache-2.0 ou MIT, au choix |
| **Dernière version sur crates.io** | [0.0.15](https://crates.io/crates/vrd/0.0.15), 1er décembre 2026 |
| **Dernière étiquette** | [v0.0.15](https://github.com/sebastienrousseau/vrd/releases/tag/v0.0.15), 1er décembre 2026, signée |
| **Source** | [github.com/sebastienrousseau/vrd](https://github.com/sebastienrousseau/vrd) |
| **Référence de l'API** | [docs.rs/vrd](https://docs.rs/vrd) |
| **Politique de sécurité** | [SECURITY.md](https://github.com/sebastienrousseau/vrd/security/policy) |

## Comment est-il versionné ?

vrd est en pré-1.0 et suit le versionnage sémantique. Ses
[politiques](https://github.com/sebastienrousseau/vrd/blob/main/doc/POLICIES.md)
visent à garder la même sortie pour une graine donnée entre deux versions
correctives et à nommer dans le CHANGELOG toute méthode dont la sortie change.
Tant que la version est en 0.0.x, lisez les notes de chaque version avant de
mettre à jour : 0.0.10 et 0.0.11 ont toutes deux modifié des sorties.
