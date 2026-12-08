---
name: "vrd"
short_name: "vrd"
title: "Performance : les mesures publiées par backend | vrd"
description: "Les durées mesurées de vrd par backend pour les tirages u32 et u64, la loi normale Ziggurat, les remplissages SIMD, split et les points quasi-aléatoires."
keywords: "benchmark vrd, performance rng Rust, vitesse Xoshiro256++, vitesse PCG, fill_bytes SIMD"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "benchmarks"
schema: "page"
changefreq: "monthly"
eyebrow: "Performance"
headline: "Combien de temps prend chaque opération"
lead: "Les mesures publiées dans le dépôt vrd, avec la machine et la version dont elles proviennent."
nav_docs: "true"
---
## Quelle est la vitesse de chaque backend ?

Voici les chiffres du fichier
[doc/BENCHMARKS.md](https://github.com/sebastienrousseau/vrd/blob/main/doc/BENCHMARKS.md)
du dépôt, relevés le 28 mai 2026 pour vrd 0.0.12 avec
`cargo bench --features simd,pcg,quasirandom --bench benchmark` : la médiane
Criterion, via le type `Random` ; plus c'est bas, mieux c'est.

| Opération | Backend ou chemin | Durée |
| :--- | :--- | ---: |
| `rand()` (`u32`) | Xoshiro256++ | 3,09 ns |
| | MT19937 | 3,12 ns |
| | PCG32 | 2,72 ns |
| | PCG64 | 4,26 ns |
| `u64()` | Xoshiro256++ | 3,10 ns |
| | MT19937 | 4,68 ns |
| | PCG32 | 3,72 ns |
| | PCG64 | 4,21 ns |
| `normal(0, 1)` | Ziggurat | 3,71 ns |
| `try_fill_bytes`, 1 Kio | scalaire | 138 ns |
| | `simd` | 63,3 ns |
| `try_fill_bytes`, 16 Kio | scalaire | 2 188 ns |
| | `simd` | 736 ns |
| `split()` | Xoshiro256++ | 326 ns |
| Point de Halton, 2 dimensions | | 20,7 ns |
| Point de Sobol, 2 dimensions | | 1,07 ns |

## Sur quelle machine ?

Le dépôt indique une machine Apple Silicon (série M) sous macOS 25.5 avec
Rust stable, en profil release (`opt-level = 3`, `lto = true`,
`codegen-units = 1`). Il ne précise pas la puce exacte. Les chiffres
diffèrent sur une autre machine ; comparez des mesures faites sur la même.

## Et la qualité statistique ?

Le dépôt contient un banc d'essai qui envoie la sortie de chaque backend dans
la suite de tests PractRand
(`cargo run --release --example crush --features crush`), mais aucun
résultat n'est encore consigné, et la CI ne l'exécute pas. Xoshiro256++,
MT19937, PCG et ChaCha20 sont des algorithmes publiés ; vrd n'a pas publié
ses propres résultats de tests pour eux.

## Comment les reproduire ?

Depuis un clone du dépôt :

```bash
cargo bench --features simd,pcg,quasirandom --bench benchmark
```

La même suite mesure aussi `fastrand` et `rand::rng()` sur la même machine.
