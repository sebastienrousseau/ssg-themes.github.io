---
name: "kyberlib"
short_name: "kyberlib"
title: "Premiers pas : s'accorder sur un secret partagé | kyberlib"
description: "Ajoutez kyberlib à un projet Rust, générez une paire de clés ML-KEM-768, encapsulez et décapsulez un secret partagé, sérialisez les clés et compilez en no_std."
keywords: "premiers pas kyberlib, exemple ML-KEM Rust, cargo add kyberlib, ML-KEM no_std"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "getting-started"
schema: "page"
changefreq: "monthly"
eyebrow: "Premiers pas"
headline: "Votre premier échange de clés ML-KEM"
lead: "D'un projet Rust vide à deux secrets partagés identiques, en un seul fichier."
nav_docs: "true"
---
## De quoi ai-je besoin ?

Rust 1.89 ou plus récent : la version minimale de Rust déclarée par kyberlib,
qu'une tâche de CI vérifie à chaque pull request. La CI exécute la suite de
tests sous Linux, macOS et Windows.

## Comment l'ajouter ?

```bash
cargo add kyberlib
cargo add rand@0.8
```

ou dans `Cargo.toml` :

```toml
[dependencies]
kyberlib = "0.0.18"
rand = "0.8"
```

kyberlib ne dépend que des traits de `rand_core` ; `rand` sert ici pour
`rand::thread_rng()` dans l'exemple ci-dessous. Tout générateur qui implémente
`rand_core::CryptoRng + RngCore` convient.

## Comment s'accorder sur un secret partagé ?

```rust
use kyberlib::{KemCore, MlKem768};

fn main() -> Result<(), kyberlib::KyberLibError> {
    let mut rng = rand::thread_rng();

    // The receiver generates a key pair and publishes `ek`.
    let (dk, ek) = MlKem768::generate(&mut rng)?;

    // The sender encapsulates against `ek` and sends `ct`.
    let (ct, ss_sender) = ek.encapsulate(&mut rng)?;

    // The receiver decapsulates `ct` with its secret key.
    let ss_receiver = dk.decapsulate(&ct);

    assert_eq!(ss_sender, ss_receiver);
    Ok(())
}
```

`ek` est la clé d'encapsulation (publique) de 1 184 octets, `ct` le chiffré de
1 088 octets, et les deux secrets partagés sont les mêmes 32 octets. Utilisez
le secret partagé comme matériau de clé, par exemple en entrée d'une fonction
de dérivation de clé, et non comme un message.

## Comment transmettre des clés ?

`as_bytes()` donne le tableau d'octets de taille fixe, et `try_from_slice` le
relit, en refusant une entrée de mauvaise longueur :

```rust
use kyberlib::MlKem768EncapKey;

let wire_bytes = ek.as_bytes().to_vec();
let ek = MlKem768EncapKey::try_from_slice(&wire_bytes)?;
// Err(KyberLibError::InvalidLength) unless exactly 1,184 bytes.
```

## Comment choisir un jeu de paramètres ?

Changez de type : `MlKem512`, `MlKem768` ou `MlKem1024`. Tous trois
implémentent `KemCore`, donc les appels ci-dessus restent les mêmes. Le
[guide de l'API](/documentation/#parameter-sets) donne leurs tailles et leurs
catégories de sécurité.

## Comment compiler pour une cible embarquée ?

Désactivez les fonctionnalités par défaut et fournissez votre propre
générateur de nombres aléatoires :

```toml
[dependencies]
kyberlib = { version = "0.0.18", default-features = false }
```

La crate se compile alors sans `std` mais a toujours besoin de `alloc`. Voir
[no_std et cibles embarquées](/features/#no-std-and-embedded-targets).

## Et ensuite ?

- Le [guide de l'API](/documentation/) pour les types, les fonctions
  historiques et les fonctionnalités Cargo.
- Le [guide de migration](/migration/) si vous venez de kyberlib 0.0.6 ou
  d'une autre crate ML-KEM.
- La référence complète de l'API sur [docs.rs](https://docs.rs/kyberlib).
