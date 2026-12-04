---
name: "vrd"
short_name: "vrd"
title: "Bien démarrer avec vrd : l'ajouter, tirer un nombre | vrd"
description: "Ajoutez vrd à un projet Rust, tirez des entiers, des flottants et des choix, fixez une graine pour une suite reproductible, choisissez un backend, compilez en no_std."
keywords: "démarrer avec vrd, cargo add vrd, exemple de nombre aléatoire Rust, rng avec graine Rust"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "getting-started"
schema: "page"
changefreq: "monthly"
eyebrow: "Bien démarrer"
headline: "Vos premiers nombres aléatoires"
lead: "D'un projet Rust vide à des nombres aléatoires reproductibles, avec graine, en un seul fichier."
nav_docs: "true"
---
## De quoi ai-je besoin ?

Rust 1.89 ou plus récent, le minimum que déclare le manifeste de vrd depuis
0.0.15.

## Comment l'ajouter ?

```bash
cargo add vrd
```

ou dans `Cargo.toml` :

```toml
[dependencies]
vrd = "0.0.15"
```

0.0.15 est la dernière version sur crates.io. La fonctionnalité par défaut
est `std`, qui active `alloc`.

## Comment tirer des nombres ?

```rust
use vrd::Random;

fn main() {
    let mut rng = Random::new();           // Xoshiro256++, seeded by the OS

    println!("u32:        {}", rng.rand());
    println!("u64:        {}", rng.u64());
    println!("[1, 100]:   {}", rng.int(1, 100));
    println!("[0.0, 1.0): {}", rng.float());
    println!("choice:     {:?}", rng.choose(&[10, 20, 30]));
}
```

`Random::new()` demande une graine au système d'exploitation et peut paniquer
si aucune n'est disponible ; `Random::from_seed` ne panique jamais.

## Comment obtenir les mêmes nombres à chaque exécution ?

Fournissez vous-même la graine :

```rust
use vrd::Random;

let mut rng = Random::from_u64_seed(0xCAFE_BABE);
let first = rng.rand(); // 2783027749 with vrd 0.0.15
```

`Random::from_seed([u8; 32])` prend à la place une graine de 32 octets.
Aucun des deux n'alloue de mémoire.

## Comment utiliser un autre backend ?

Appelez son constructeur ; les méthodes restent les mêmes.

```rust
use vrd::Random;

let mut mt = Random::new_mersenne_twister(); // MT19937
let mut pcg = Random::new_pcg32();           // needs the pcg feature
let mut secure = Random::new_secure();       // ChaCha20, needs the crypto feature
let token = secure.base64_token(32);
```

```toml
[dependencies]
vrd = { version = "0.0.15", features = ["pcg", "crypto"] }
```

## Comment compiler pour une cible embarquée ?

Désactivez les fonctionnalités par défaut et fournissez la graine :

```toml
[dependencies]
vrd = { version = "0.0.15", default-features = false }
```

```rust
use vrd::Random;

let mut rng = Random::from_seed([0x42u8; 32]);
let n = rng.rand();
```

## Et ensuite ?

- Le [guide de l'API](/documentation/) pour chaque méthode et chaque
  fonctionnalité Cargo.
- Le [guide de migration](/migration/) si vous venez de `rand`, de
  `fastrand` ou d'un ancien vrd.
- La référence complète de l'API sur [docs.rs](https://docs.rs/vrd).
