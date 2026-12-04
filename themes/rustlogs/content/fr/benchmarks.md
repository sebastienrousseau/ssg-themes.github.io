---
name: "rlg"
short_name: "rlg"
title: "Performances : le coût de fire() pour l'appelant | rlg"
description: "Le coût mesuré de fire() de rlg face à tracing et log sur un runner GitHub, les chiffres de contention, et comment les reproduire."
keywords: "benchmark rlg, performances de journalisation Rust, rlg contre tracing, latence de fire()"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "benchmarks"
schema: "page"
changefreq: "monthly"
eyebrow: "Performances"
headline: "Ce qu'un enregistrement coûte à votre thread"
lead: "Des mesures publiées dans le dépôt rlg, avec la machine dont elles viennent et ce qu'elles ne montrent pas."
nav_docs: "true"
---
## Qu'est-ce qui est mesuré ?

La suite `competitive_bench` mesure le coût, pour le **thread appelant**,
de l'émission d'un enregistrement. Les trois concurrents ne font pas le même
travail :

- **`fire()` de rlg** vérifie le niveau et pousse l'enregistrement dans le
  tampon circulaire. Le formatage et les entrées-sorties ont lieu plus tard,
  sur le thread d'arrière-plan, et ne sont pas dans la partie chronométrée.
- **`tracing::info!`** passe par un abonné `tracing_subscriber::fmt` qui
  formate l'événement sur le thread appelant et l'écrit dans un writer qui le
  jette.
- **`log::info!`** va vers un logger qui ne fait rien : le coût de la façade
  seule.

## Les chiffres

D'après le fichier
[docs/BENCHMARKS.md](https://github.com/sebastienrousseau/rlg/blob/main/docs/BENCHMARKS.md)
du dépôt : une exécution sur un runner GitHub `ubuntu-latest`, Rust stable,
profil release, sur la branche de version 0.0.13
([exécution 36802323103](https://github.com/sebastienrousseau/rlg/actions/runs/36802323103)),
publiée le 1er octobre 2026. Ces chiffres précèdent le travail sur la
contention de la 0.0.14 décrit plus bas et n'ont pas été republiés depuis :
ils décrivent donc la 0.0.13, pas la 0.0.23. Temps typique par itération,
avec l'intervalle de confiance à 95 % de Criterion.

| Scénario | `fire()` de rlg | `tracing::info!` | `log::info!` (sans effet) |
| :--- | ---: | ---: | ---: |
| Un enregistrement | 598 ns (582 à 615) | 591 ns (589 à 593) | 2,7 ns |
| Un enregistrement, 3 attributs | 947 ns (923 à 969) | 1 117 ns (1 115 à 1 120) | 3,0 ns |
| Rafale de 10 000 enregistrements | 6,86 ms (6,57 à 7,20) | 6,97 ms (6,95 à 7,00) | 0,03 ms |
| Distribution des latences | 649 ns (639 à 659) | 587 ns (585 à 590) | 2,7 ns |

## Comment les lire ?

Sur le thread appelant, rlg coûte à peu près ce que coûte `tracing`, et moins
avec des attributs, alors que `tracing` a déjà formaté l'événement et rlg pas
encore. Ce que rlg apporte, c'est que l'appelant n'attend jamais les
entrées-sorties de la sortie, ce que le writer de cette suite, qui jette tout,
ne met pas à l'épreuve. La vitesse des runners varie d'une exécution à
l'autre : comparez à l'intérieur d'une même exécution, pas entre exécutions.

## Et avec plusieurs threads ?

La version 0.0.14 a réduit la contention entre producteurs. Sur la machine de
développement du mainteneur, avec huit threads qui journalisent en même
temps, `fire()` est passé de 3,9 à 1,8 µs par appel, et de 3,0 à 0,95 µs avec
la fonctionnalité `fast-queue`. Ces chiffres viennent du
[CHANGELOG](https://github.com/sebastienrousseau/rlg/blob/main/CHANGELOG.md),
pas d'une exécution publiée.

## Comment les reproduire ?

Depuis un clone du dépôt :

```bash
cargo bench -p rlg --bench competitive_bench
```

Chaque tag de version exécute aussi tous les benchmarks de l'espace de
travail sur un runner GitHub et conserve le rapport Criterion comme artefact
de workflow pendant 90 jours.
