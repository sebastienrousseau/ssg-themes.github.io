---
name: "vrd"
short_name: "vrd"
title: "Passer à vrd depuis rand, fastrand ou un ancien vrd | vrd"
description: "Comment passer de rand ou d'une ancienne version de vrd à vrd 0.0.15 : les appels équivalents, les traits rand de vrd et ce qui change pour une graine."
keywords: "migration vrd, rand vers vrd, fastrand vers vrd, mise à jour vrd 0.0.6"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "migration"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "Passer à vrd, ou à un vrd plus récent"
lead: "Les appels qui changent quand vous quittez rand, et ce qui a changé dans vrd depuis l'ancien site."
nav_migration: "true"
---
## Depuis rand 0.10

| rand 0.10 | vrd |
| :--- | :--- |
| `let mut rng = rand::rng();` | `let mut rng = Random::new();` |
| `rng.random::<u32>()` | `rng.rand()` |
| `rng.random_range(0..n)` | `rng.uint(0, n - 1)` |
| `rng.fill_bytes(&mut buf)` | `rng.try_fill_bytes(&mut buf).unwrap()` |
| `slice.choose(&mut rng)` | `rng.choose(slice)` |
| `slice.shuffle(&mut rng)` | `rng.shuffle(slice)` |
| `StdRng::seed_from_u64(s)` | `Random::from_u64_seed(s)` |
| `ChaCha20Rng::from_seed(s)` | `Random::from_secure_seed(s)` (`crypto`) |
| `ChaCha20Rng::from_os_rng()` | `Random::new_secure()` (`crypto`) |

Inutile de changer tous les appels d'un coup : `Random` implémente les traits
`TryRng` et `SeedableRng` de rand, et peut donc être passé à du code qui
attend ces traits. `try_fill_bytes` demande que le trait `TryRng` de rand
soit importé. `uint` prend une borne supérieure incluse, d'où `n - 1`.

## Depuis un ancien vrd

Le site que vous avez peut-être lu décrivait vrd 0.0.6, construit autour du
Mersenne Twister. Les versions 0.0.10 et 0.0.11 ont changé cela :

- `Random::new()` est Xoshiro256++, et non plus le Mersenne Twister.
  Utilisez `Random::new_mersenne_twister()` pour garder MT19937.
- `int`, `uint` et `random_range` sont sans biais, et renvoient donc
  d'autres valeurs qu'avant 0.0.10 pour la même graine.
- `normal()` utilise la méthode Ziggurat depuis 0.0.11, ce qui change aussi
  sa sortie pour une graine.
- La méthode générique `fill()` a disparu : utilisez `try_fill_bytes` du
  trait `TryRng` de rand, ou construisez des valeurs à partir de `rand()` et
  `u64()`.
- La fonctionnalité `logging` et les fonctions serde_json, YAML et TOML ont
  disparu ; utilisez `serde` directement avec la fonctionnalité `serde`.
- `Random` ne dérive plus `Eq`, `Hash`, `Ord` ni `PartialOrd`.

Le [CHANGELOG](https://github.com/sebastienrousseau/vrd/blob/main/CHANGELOG.md)
liste chaque changement, version par version.
