---
name: "kyberlib"
short_name: "kyberlib"
title: "Guide de l'API : jeux de paramètres, types, fonctionnalités | kyberlib"
description: "L'API de kyberlib : les types et tailles ML-KEM-512, 768 et 1024, l'API typée KemCore, les fonctions historiques, chaque fonctionnalité Cargo et les crates."
keywords: "api kyberlib, KemCore, MlKem768, fonctionnalités cargo kyberlib, tailles de clé ML-KEM"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "documentation"
schema: "page"
changefreq: "monthly"
eyebrow: "Guide de l'API"
headline: "Comment s'articule l'API de kyberlib"
lead: "Les types, les tailles et les fonctionnalités entre lesquels choisir, avec la référence complète sur docs.rs."
nav_docs: "true"
---
## Jeux de paramètres

| Type | Catégorie de sécurité NIST | Rang du module | Clé d'encapsulation | Clé de décapsulation | Chiffré | Secret partagé |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `MlKem512` | 1 | 2 | 800 o | 1 632 o | 768 o | 32 o |
| `MlKem768` | 3 | 3 | 1 184 o | 2 400 o | 1 088 o | 32 o |
| `MlKem1024` | 5 | 4 | 1 568 o | 3 168 o | 1 568 o | 32 o |

Chaque type porte ces tailles sous forme de constantes, par exemple
`MlKem768::PUBLIC_KEY_BYTES` et `MlKem768::CIPHERTEXT_BYTES`, ainsi qu'une
chaîne `ALGORITHM_ID` telle que `"ML-KEM-768"`.

## API typée et fonctions historiques

kyberlib offre deux surfaces au-dessus du même code FIPS 203. Le code nouveau
devrait utiliser l'API typée.

| Action | API typée `KemCore` | Fonctions libres historiques |
| :--- | :--- | :--- |
| Générer une paire de clés | `MlKem768::generate(&mut rng)?` | `kyberlib::keypair(&mut rng)?` |
| Encapsuler | `ek.encapsulate(&mut rng)?` | `kyberlib::encapsulate(&public, &mut rng)?` |
| Décapsuler | `dk.decapsulate(&ct)`, sans `Result` | `kyberlib::decapsulate(&ct, &secret)?` |
| Type de clé secrète | `MlKem768DecapKey` : pas `Copy`, `Debug` masqué | Tableaux d'octets `Keypair { public, secret }` |

L'API typée impose l'hygiène des secrets par les types. Les fonctions
historiques prennent et renvoient des tableaux d'octets bruts, ce qui aide
lors d'une migration depuis la 0.0.6 ou d'une sérialisation, mais il revient
alors à l'appelant de ne pas copier ni journaliser les octets secrets. La
surface historique est ML-KEM-768 et reste pour la compatibilité.

## Fonctionnalités Cargo

| Fonctionnalité | Par défaut | Effet |
| :--- | :---: | :--- |
| `std` | oui | Ajoute `std::error::Error` pour `KyberLibError`. À désactiver pour `no_std`. |
| `fips` | non | Exécute l'API typée dans le module FIPS d'AWS-LC via `aws-lc-rs`. Nécessite CMake, Go et un compilateur C. |
| `hazmat` | non | Expose les primitives IND-CPA sous le KEM et les échanges de clés `Uake` et `Ake`. Contourne la transformation de Fujisaki-Okamoto : pour la recherche et les tests uniquement. |
| `90s`, `90s-fixslice` | non | La variante AES-CTR et SHA-2 de Kyber Round 3. Hors FIPS 203 ; conservée pour la compatibilité. |
| `verified` | non | Réservée à un backend `libcrux-ml-kem`. L'activer ne change encore rien. |
| `wasm`, `zeroize` | non | Sans effet, conservées pour la compatibilité avec la 0.0.6. |

Le jeu de paramètres est un type, pas une fonctionnalité : `MlKem512`,
`MlKem768` et `MlKem1024` fonctionnent dans tout build. Les fonctionnalités
`kyber512`, `kyber768` et `kyber1024` ont été supprimées en 0.0.17, et les
fonctionnalités `avx2` et `nasm` en 0.0.16.

## Échange de clés authentifié

`Uake` (le serveur est authentifié) et `Ake` (les deux parties sont
authentifiées) enveloppent la surface historique dans une poignée de main
d'échange de clés. Depuis la 0.0.15, ils se trouvent dans
`kyberlib::hazmat::kex`, derrière la fonctionnalité `hazmat`, car leur
authentification n'est qu'implicite : il n'y a ni confirmation de clé ni
liaison de la transcription, et aucun des deux protocoles n'est normalisé
([ADR 0008](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0008-kex-to-hazmat.md)).

```rust
use kyberlib::{hazmat::kex::Uake, keypair};

let mut alice = Uake::new();
let mut bob = Uake::new();
let bob_keys = keypair(&mut rng)?;

let client_init = alice.client_init(&bob_keys.public, &mut rng)?;
let server_send = bob.server_receive(client_init, &bob_keys.secret, &mut rng)?;
alice.client_confirm(server_send)?;

assert_eq!(alice.shared_secret, bob.shared_secret);
```

## Crates de l'espace de travail

| Crate | Ce que c'est | Sur crates.io |
| :--- | :--- | :--- |
| `kyberlib` | La bibliothèque principale : FIPS 203 ML-KEM, `no_std` avec `alloc` | [Oui](https://crates.io/crates/kyberlib) |
| `kyberlib-wasm` | Liaisons `wasm-bindgen` pour les navigateurs et les environnements JavaScript | [Oui](https://crates.io/crates/kyberlib-wasm) |
| `kyberlib-hybrid` | Les groupes hybrides TLS 1.3 X25519MLKEM768, SecP256r1MLKEM768 et SecP384r1MLKEM1024, et le KEM X-Wing | Pas avant l'audit |
| `kyberlib-pkcs8` | PKCS#8, SubjectPublicKeyInfo et PEM selon la RFC 9935, PKCS#8 chiffré compris | Pas avant l'audit |

## Où est la référence complète ?

Chaque élément public est documenté, ce que la crate impose avec
`#![deny(missing_docs)]`. La référence est publiée sur
[docs.rs/kyberlib](https://docs.rs/kyberlib), et les décisions de conception
sont dans les
[enregistrements de décisions d'architecture](https://github.com/sebastienrousseau/kyberlib/tree/main/docs/adr)
du dépôt.
