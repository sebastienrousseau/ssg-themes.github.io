---
name: "vrd"
short_name: "vrd"
title: "Fonctionnalités : backends, distributions et suites | vrd"
description: "Ce que fait vrd : Xoshiro256++ par défaut, backends Mersenne Twister, PCG et ChaCha20, intervalles sans biais, distributions, suites quasi-aléatoires et no_std."
keywords: "fonctionnalités vrd, Xoshiro256++ Rust, Mersenne Twister Rust, PCG Rust, ChaCha20 Rust, suite de Sobol Rust, rng no_std"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Fonctionnalités"
headline: "Ce que fait vrd, et où il s'arrête"
lead: "Chaque section dit ce qu'est la fonctionnalité, quelle fonctionnalité Cargo l'active et ce qu'elle ne fait pas."
nav_features: "true"
---
## Xoshiro256++ par défaut

**`Random::new()` crée un générateur Xoshiro256++ initialisé par le système
d'exploitation.** Son état fait 32 octets et sa période 2<sup>256</sup> - 1 ;
les graines passent d'abord par SplitMix64, si bien que même une graine
médiocre donne un état bien mélangé.

```rust
use vrd::Random;

let mut rng = Random::new();
let n: u32 = rng.rand();      // any u32
let die = rng.int(1, 6);      // i32 in [1, 6]
let x = rng.double();         // f64 in [0.0, 1.0)
let coin = rng.bool(0.5);     // true half the time
```

Les intervalles sont sans biais : `int`, `uint`, `random_range` et `bounded`
utilisent la méthode quasi sans division de Lemire plutôt qu'un simple reste.
`float` remplit les 24 bits de la mantisse d'un `f32` et `double` les 53 bits
d'un `f64`.

## Choisir un backend

**Chaque backend se trouve derrière le même type `Random`.** Choisissez-le
par son constructeur :

| Backend | Constructeur | État | Fonctionnalité Cargo | Adapté aux secrets |
| :--- | :--- | ---: | :--- | :---: |
| Xoshiro256++ | `Random::new()` | 32 o | par défaut | non |
| Mersenne Twister (MT19937) | `Random::new_mersenne_twister()` | 2 488 o | `alloc` | non |
| PCG32 | `Random::new_pcg32()` | 16 o | `pcg` | non |
| PCG64 | `Random::new_pcg64()` | 32 o | `pcg` | non |
| ChaCha20 | `Random::new_secure()` | alloué sur le tas | `crypto` | oui |

Le Mersenne Twister sert à reproduire une sortie MT19937 existante, comme des
données de référence d'anciens outils ; utilisez-le quand vous avez besoin de
sa suite exacte. Le backend ChaCha20 enveloppe `rand_chacha`, l'implémentation
du projet rand, plutôt qu'un chiffrement écrit pour vrd.

## Distributions

**Quatre distributions sont intégrées** : `uniform(low, high)`,
`normal(mean, std_dev)`, `exponential(rate)` et `poisson(mean)`. `normal`
utilise la méthode Ziggurat. Le trait `Distribution<T>` vous permet d'ajouter
les vôtres :

```rust
use vrd::{Distribution, Random};

struct Bernoulli { p: f64 }

impl Distribution<bool> for Bernoulli {
    fn sample(&self, rng: &mut Random) -> bool {
        rng.double() < self.p
    }
}

let mut rng = Random::from_u64_seed(1);
let heads = Bernoulli { p: 0.5 }.sample(&mut rng);
```

Les distributions paniquent sur des paramètres invalides, comme une moyenne
non finie, avec un message qui nomme le paramètre. Pour les lois gamma,
binomiale, log-normale et les autres, utilisez `rand_distr`.

## Suites reproductibles

**La même graine donne la même suite.** `Random::from_u64_seed(u64)` et
`Random::from_seed([u8; 32])` sont déterministes et n'allouent rien :

```rust
use vrd::Random;

let mut a = Random::from_u64_seed(0xCAFE_BABE);
let mut b = Random::from_u64_seed(0xCAFE_BABE);
assert_eq!(a.rand(), b.rand()); // 2783027749 both times with vrd 0.0.15
```

Avec la fonctionnalité `serde`, un générateur se sérialise et se restaure
avec son état complet, si bien qu'un calcul peut reprendre là où il s'est
arrêté. Pour le travail en parallèle, `Random::split()` renvoie un second
flux Xoshiro256++ en avance de 2<sup>128</sup> tirages sur le premier ; sur
les autres backends, il renvoie `None` : donnez alors à chaque tâche sa
propre graine.

## Tranches, jetons et identifiants

**Les tâches courantes sont des méthodes de `Random`** : `choose`,
`shuffle`, `sample` et `sample_with_replacement` sur les tranches ; `bytes`,
`string`, `fill_array` et des itérateurs sur `u32`, `u64` et les octets ; et
des identifiants :

| Méthode | Renvoie |
| :--- | :--- |
| `uuid_v4_bytes()` | Un UUID version 4 en `[u8; 16]`, sans allocation |
| `uuid_v4()` | Le même UUID en chaîne avec tirets |
| `hex_token(n)` | `n` octets aléatoires en `2n` caractères hexadécimaux minuscules |
| `base64_token(n)` | `n` octets aléatoires en base64 compatible URL, sans remplissage |

Ils viennent du backend qu'utilise le `Random`. Pour un jeton de session ou
une clé d'API, appelez-les sur `Random::new_secure()`.

## Suites quasi-aléatoires

**La fonctionnalité `quasirandom` ajoute des suites à faible discrépance**
pour l'intégration et l'échantillonnage de Monte-Carlo, qui couvrent un
espace plus uniformément que des points aléatoires :

```rust
use vrd::quasirandom::{HaltonSequence, SobolSequence, VanDerCorputSequence};

let mut vdc = VanDerCorputSequence::new(2);  // 0.5, 0.25, 0.75, ...
let mut halton = HaltonSequence::new(2);     // up to 32 dimensions
let mut sobol = SobolSequence::new(6);       // up to 6 dimensions

let x = vdc.next_point();
let p = halton.next_point::<2>();
let q = sobol.next_point::<6>();
```

Sobol s'arrête à six dimensions : aller au-delà demande des nombres de
direction que vrd ne fournit pas encore.

## Remplissage d'octets SIMD

**La fonctionnalité `simd` remplit les tampons d'octets avec plusieurs flux à
la fois** : deux états Xoshiro256++ sur AArch64 NEON, quatre sur x86-64 AVX2.
Dans les mesures publiées, elle était 2,18 fois plus rapide que le chemin
scalaire pour 1 Kio et 2,97 fois pour 16 Kio. Sa sortie pour une graine
diffère de celle du chemin scalaire : laissez-la désactivée là où vous avez
besoin d'un flux d'octets reproductible.

## no_std, embarqué et WebAssembly

**Sans les fonctionnalités par défaut, vrd n'a besoin ni de la bibliothèque
standard ni d'un allocateur :**

```toml
[dependencies]
vrd = { version = "0.0.15", default-features = false }
```

Fournissez vous-même la graine avec `Random::from_seed` ou
`Random::from_u64_seed`, puisqu'il n'y a pas de système d'exploitation à qui
la demander. La fonctionnalité `alloc` ajoute les méthodes qui renvoient un
`Vec` ou une `String` et le Mersenne Twister. La CI vérifie les deux
constructions pour `thumbv7em-none-eabihf` (Cortex-M4F et M7F) et
`wasm32-unknown-unknown`. En WebAssembly, fournissez la graine ou activez
l'entropie via `getrandom` dans votre propre crate.

## Compatible avec rand

**`Random` et chaque backend implémentent les traits `TryRng` et
`SeedableRng` de rand 0.10**, et donc `Rng` : vous pouvez passer un
générateur vrd à du code écrit pour les traits de rand. Le
[guide de migration](/migration/) fait correspondre les appels de rand à
ceux de vrd.

## Outil en ligne de commande

**`cargo install vrd` installe une petite commande `vrd`** qui affiche des
valeurs `u32` aléatoires, une par ligne :

```bash
vrd            # one number
vrd 16         # sixteen numbers
vrd 8 0xCAFE   # eight numbers from the seed 0xCAFE
```
