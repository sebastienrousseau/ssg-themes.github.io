---
name: "kyberlib"
short_name: "kyberlib"
title: "Fonctionnalités : FIPS 203, ACVP et canaux auxiliaires | kyberlib"
description: "kyberlib implémente les trois jeux FIPS 203 ML-KEM, passe 180/180 vecteurs ACVP du NIST, n'a aucun code unsafe et fonctionne en no_std et en WebAssembly."
keywords: "fonctionnalités kyberlib, ML-KEM-768, ML-KEM-1024, ACVP, KyberSlash, zeroize, no_std, wasm"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Fonctionnalités"
headline: "Ce que fait kyberlib, et où elle s'arrête"
lead: "Chaque section dit ce qu'est la fonctionnalité, comment elle est vérifiée et ce qu'elle ne couvre pas encore."
nav_features: "true"
---
## FIPS 203 ML-KEM

**kyberlib implémente les trois jeux de paramètres ML-KEM définis par FIPS
203.** Chacun est un type, `MlKem512`, `MlKem768` ou `MlKem1024`, et chacun
implémente le trait scellé `KemCore` : le jeu de paramètres se choisit à
l'appel plutôt que par une fonctionnalité Cargo, et les trois peuvent servir
dans le même build.

```rust
use kyberlib::{KemCore, MlKem1024};

let (dk, ek) = MlKem1024::generate(&mut rng)?;
let (ct, ss_sender) = ek.encapsulate(&mut rng)?;
let ss_receiver = dk.decapsulate(&ct);
assert_eq!(ss_sender, ss_receiver);
```

La décapsulation applique le rejet implicite (FIPS 203, section 6.3) : un
chiffré altéré ne produit pas d'erreur, mais un secret partagé pseudo-aléatoire,
donc `decapsulate` ne renvoie pas de `Result` et ne se branche jamais selon la
validité du chiffré. Les anciennes fonctions libres `keypair`, `encapsulate`
et `decapsulate` fonctionnent toujours et appellent l'API typée ; le
[guide de l'API](/documentation/#typed-api-and-legacy-functions) compare les
deux.

## Conformité ACVP du NIST

**Les 180 vecteurs de test fonctionnels du protocole ACVP (Automated
Cryptographic Validation Protocol) du NIST passent.** Les vecteurs proviennent
de [usnistgov/ACVP-Server](https://github.com/usnistgov/ACVP-Server), sont
versionnés dans le dépôt avec leurs empreintes SHA-256, et sont exécutés en CI
par `crates/kyberlib/tests/test_acvp.rs` :

| Jeu de paramètres | Génération de clés | Encapsulation | Décapsulation |
| :--- | ---: | ---: | ---: |
| ML-KEM-512 | 25 / 25 | 25 / 25 | 10 / 10 |
| ML-KEM-768 | 25 / 25 | 25 / 25 | 10 / 10 |
| ML-KEM-1024 | 25 / 25 | 25 / 25 | 10 / 10 |

Exécutez-les vous-même depuis un clone du dépôt avec `make acvp`. Les 60
vecteurs de contrôle de clé du même corpus, qui vérifient que des clés
malformées sont rejetées, ne sont pas encore exécutés.

Passer les vecteurs ACVP montre que la sortie correspond à la norme octet pour
octet. Ce n'est pas une validation FIPS 140-3, qu'une crate en Rust pur ne peut
pas obtenir seule ; voir la [page sécurité](/security/#fips-140-3).

## Aucun code unsafe

**La crate principale se compile avec `#![forbid(unsafe_code)]` dans tous les
builds.** Le compilateur rejette tout bloc `unsafe`, et aucun attribut interne
ne peut lever l'interdiction. Le backend AVX2 du dépôt, qui n'a jamais compilé,
a été supprimé en 0.0.16
([ADR 0009](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0009-remove-avx2-backend.md)) ;
l'accélération SIMD est prévue via le backend libcrux
([ticket #171](https://github.com/sebastienrousseau/kyberlib/issues/171)).

## Arithmétique exempte de KyberSlash

**Aucune division ni aucun reste ne porte sur des valeurs dérivées de
secrets.** KyberSlash (TCHES 2025) a montré qu'une division matérielle sur des
données secrètes laisse fuir le temps d'exécution. kyberlib réduit modulo `q`
par multiplication et décalage de Barrett. L'audit est consigné dans
l'[ADR 0003](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0003-kyberslash-audit.md),
et `scripts/kyberslash-guard.sh` s'exécute en CI sur chaque pull request, et
fait échouer le build si un `/` ou un `%` sur `KYBER_Q` apparaît dans le code.

## Des clés secrètes qui se nettoient seules

**Le système de types gère l'hygiène des secrets pour vous.** Les clés de
décapsulation (`MlKem512DecapKey`, `MlKem768DecapKey`, `MlKem1024DecapKey`) ne
sont pas `Copy`, donc une affectation ne peut pas laisser de copie égarée sur
la pile. Elles et le `SharedSecret` sont `ZeroizeOnDrop` : leur mémoire est
écrasée quand ils sortent de portée. Leur sortie `Debug` est masquée, si bien
qu'une ligne de journal ou un message de panique ne peut pas afficher la clé :

```text
MlKem768DecapKey([REDACTED 2400 bytes])
SharedSecret([REDACTED 32 bytes])
```

Les clés publiques et les chiffrés ne sont pas secrets et restent `Copy`.

## `no_std` et cibles embarquées

**Le cœur se compile sans la bibliothèque standard de Rust.** Désactivez les
fonctionnalités par défaut :

```toml
[dependencies]
kyberlib = { version = "0.0.18", default-features = false }
```

Il a toujours besoin de `alloc`. kyberlib ne cherche jamais d'aléa elle-même :
chaque fonction qui en a besoin prend un générateur fourni par l'appelant qui
implémente `rand_core::CryptoRng + RngCore`, donc sur du matériel nu vous
passez votre générateur matériel. Une tâche de CI compile la crate ainsi à
chaque pull request.

## WebAssembly

**[kyberlib-wasm](https://crates.io/crates/kyberlib-wasm) enveloppe la
bibliothèque avec `wasm-bindgen`** pour les navigateurs et les environnements
JavaScript. Elle exporte `keypair`, `encapsulate`, `decapsulate` et `sha3_256`
(WebCrypto n'a pas de SHA-3) ainsi que les classes `Keys`, `Kex` et `Params`,
et se compile avec `wasm-pack` :

```bash
git clone https://github.com/sebastienrousseau/kyberlib.git
cd kyberlib
wasm-pack build crates/kyberlib-wasm --release --target web
```

Les liaisons WebAssembly utilisent ML-KEM-768. kyberlib-wasm est publiée sur
crates.io ; elle n'est pas sur npm.

## Échange de clés hybride

**La crate `kyberlib-hybrid` implémente les trois groupes hybrides TLS 1.3**
de `draft-ietf-tls-ecdhe-mlkem-05` : X25519MLKEM768, SecP256r1MLKEM768 et
SecP384r1MLKEM1024, chacun vérifié face à rustls dans les deux sens. Elle
implémente aussi le KEM X-Wing de `draft-connolly-cfrg-xwing-kem-11`, vérifié
avec les vecteurs de test du brouillon. Pour X25519MLKEM768, la part du client
fait 1 216 octets, celle du serveur 1 120 octets, et le secret partagé combiné
64 octets. La crate est dans le dépôt mais reste non publiée sur crates.io
jusqu'à l'audit indépendant ; utilisez-la comme dépendance git.

## Fichiers de clés

**La crate `kyberlib-pkcs8` lit et écrit les clés ML-KEM en PKCS#8,
SubjectPublicKeyInfo et PEM** selon la RFC 9935, PKCS#8 chiffré par mot de
passe compris, octet pour octet avec OpenSSL 3.5. Comme la crate hybride, elle
reste non publiée jusqu'à l'audit.

## Un module FIPS 140-3 quand il vous en faut un

**La fonctionnalité `fips` exécute l'API ML-KEM typée dans le module FIPS
d'AWS-LC** via `aws-lc-rs`, avec la même API et les mêmes encodages de clés.
Sa compilation nécessite CMake, Go et un compilateur C ; la
[page sécurité](/security/#fips-140-3) explique ce qu'elle couvre et ne couvre
pas.

## Versions signées

**Le workflow de publication signe et atteste ce qu'il publie.** Pour chaque
version, il construit le fichier `.crate`, le signe avec cosign sans clé
(Fulcio et Rekor, sans clé de signature à longue durée de vie), enregistre la
provenance de build SLSA avec les attestations d'artefacts de GitHub, et
génère une nomenclature cryptographique CycloneDX. La crate kyberlib 0.0.18
sur crates.io porte cette provenance ; la
[page sécurité](/security/#verifying-a-release) montre comment la vérifier.
