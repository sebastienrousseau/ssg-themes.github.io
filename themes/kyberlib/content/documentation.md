---
name: "kyberlib"
short_name: "kyberlib"
title: "API guide: parameter sets, types, features | kyberlib"
description: "kyberlib's API: the ML-KEM-512, 768 and 1024 types and sizes, the typed KemCore API, the legacy functions, every Cargo feature and the workspace crates."
keywords: "kyberlib api, KemCore, MlKem768, kyberlib cargo features, ML-KEM key sizes"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
translation_key: "documentation"
schema: "page"
changefreq: "monthly"
eyebrow: "API guide"
headline: "How the kyberlib API fits together"
lead: "The types, sizes and features you choose between, with the full reference on docs.rs."
nav_docs: "true"
---
## Parameter sets

| Type | NIST security category | Module rank | Encapsulation key | Decapsulation key | Ciphertext | Shared secret |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `MlKem512` | 1 | 2 | 800 B | 1,632 B | 768 B | 32 B |
| `MlKem768` | 3 | 3 | 1,184 B | 2,400 B | 1,088 B | 32 B |
| `MlKem1024` | 5 | 4 | 1,568 B | 3,168 B | 1,568 B | 32 B |

Each type carries these sizes as constants, for example
`MlKem768::PUBLIC_KEY_BYTES` and `MlKem768::CIPHERTEXT_BYTES`, and an
`ALGORITHM_ID` string such as `"ML-KEM-768"`.

## Typed API and legacy functions

kyberlib has two surfaces over the same FIPS 203 code. New code should use the
typed one.

| Action | Typed `KemCore` API | Legacy free functions |
| :--- | :--- | :--- |
| Generate a key pair | `MlKem768::generate(&mut rng)?` | `kyberlib::keypair(&mut rng)?` |
| Encapsulate | `ek.encapsulate(&mut rng)?` | `kyberlib::encapsulate(&public, &mut rng)?` |
| Decapsulate | `dk.decapsulate(&ct)`, no `Result` | `kyberlib::decapsulate(&ct, &secret)?` |
| Secret key type | `MlKem768DecapKey`: not `Copy`, redacted `Debug` | `Keypair { public, secret }` byte arrays |

The typed API enforces secret hygiene in the types. The legacy functions take
and return raw byte arrays, which helps when migrating from 0.0.6 or
serialising, but the caller then owns the job of not copying or logging the
secret bytes. The legacy surface is ML-KEM-768 and stays for compatibility.

## Cargo features

| Feature | Default | What it does |
| :--- | :---: | :--- |
| `std` | yes | Adds `std::error::Error` for `KyberLibError`. Turn off for `no_std`. |
| `fips` | no | Runs the typed API inside the AWS-LC FIPS module through `aws-lc-rs`. Needs CMake, Go and a C compiler. |
| `hazmat` | no | Exposes the IND-CPA primitives under the KEM and the `Uake` and `Ake` key exchanges. Bypasses the Fujisaki-Okamoto transform: for research and testing only. |
| `90s`, `90s-fixslice` | no | Kyber Round 3's AES-CTR and SHA-2 variant. Not part of FIPS 203; kept for compatibility. |
| `verified` | no | Reserved for a `libcrux-ml-kem` backend. Enabling it does nothing yet. |
| `wasm`, `zeroize` | no | No-ops kept for compatibility with 0.0.6. |

The parameter set is a type, not a feature: `MlKem512`, `MlKem768` and
`MlKem1024` work in every build. The `kyber512`, `kyber768` and `kyber1024`
features were removed in 0.0.17, and the `avx2` and `nasm` features in
0.0.16.

## Authenticated key exchange

`Uake` (the server is authenticated) and `Ake` (both sides are
authenticated) wrap the legacy surface in a key-exchange handshake. Since
0.0.15 they live in `kyberlib::hazmat::kex`, behind the `hazmat` feature,
because their authentication is implicit only: there is no key confirmation
or transcript binding, and neither protocol is standardised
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

## Crates in the workspace

| Crate | What it is | On crates.io |
| :--- | :--- | :--- |
| `kyberlib` | The core library: FIPS 203 ML-KEM, `no_std` with `alloc` | [Yes](https://crates.io/crates/kyberlib) |
| `kyberlib-wasm` | `wasm-bindgen` bindings for browsers and JavaScript runtimes | [Yes](https://crates.io/crates/kyberlib-wasm) |
| `kyberlib-hybrid` | The TLS 1.3 hybrid groups X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024, and the X-Wing KEM | Not until the audit |
| `kyberlib-pkcs8` | PKCS#8, SubjectPublicKeyInfo and PEM per RFC 9935, including encrypted PKCS#8 | Not until the audit |

## Where is the full reference?

Every public item is documented, which the crate enforces with
`#![deny(missing_docs)]`. The rendered reference is on
[docs.rs/kyberlib](https://docs.rs/kyberlib), and the design decisions are in
the repository's
[architecture decision records](https://github.com/sebastienrousseau/kyberlib/tree/main/docs/adr).
