---
name: "kyberlib"
short_name: "kyberlib"
title: "Migrer depuis la 0.0.6 ou une autre crate ML-KEM | kyberlib"
description: "Comment passer de kyberlib 0.0.6 (CRYSTALS-Kyber Round 3) à FIPS 203 ML-KEM, et ce qui change quand vous passez à kyberlib depuis une autre crate ML-KEM."
keywords: "migration kyberlib, CRYSTALS-Kyber vers ML-KEM, migration pqcrypto-kyber, alternative à la crate ml-kem"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "migration"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "Passer à l'API FIPS 203 de kyberlib"
lead: "Ce qui casse lors d'une mise à jour depuis kyberlib 0.0.6 ou 0.0.11, et ce qu'il faut vérifier en venant d'une autre crate."
nav_migration: "true"
---
## Depuis kyberlib 0.0.6 ou antérieure

**Régénérez toutes les clés stockées.** La version 0.0.7 est passée de
CRYSTALS-Kyber Round 3 à FIPS 203 ML-KEM, qui ajoute un séparateur de domaine
à la génération de clés, supprime le hachage du message d'encapsulation et
remplace l'étape finale de dérivation de clé et la valeur de rejet par celles
de FIPS 203. Les clés secrètes, chiffrés et secrets partagés produits avec la
0.0.6 ne fonctionnent pas avec la 0.0.7 ni les suivantes : les deux parties
doivent donc migrer ensemble. Les changements au niveau des octets sont
décrits dans
l'[ADR 0001](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/adr/0001-fips203-migration.md).

```diff
 [dependencies]
-kyberlib = "0.0.6"
+kyberlib = "0.0.18"
```

Les fonctions libres compilent toujours et appellent désormais l'API typée.
Passer à l'API typée est facultatif mais recommandé :

```diff
-let keys = kyberlib::keypair(&mut rng)?;
-let (ct, ss_a) = kyberlib::encapsulate(&keys.public, &mut rng)?;
-let ss_b = kyberlib::decapsulate(&ct, &keys.secret)?;
+let (dk, ek) = kyberlib::MlKem768::generate(&mut rng)?;
+let (ct, ss_a) = ek.encapsulate(&mut rng)?;
+let ss_b = dk.decapsulate(&ct);
```

Autres changements de la 0.0.7 qui peuvent casser un build :

- `Keypair` n'est plus `Copy`, de sorte qu'une clé secrète ne peut pas être
  dupliquée par accident ; clonez-la explicitement là où il vous en faut
  vraiment deux.
- `Keypair::import` remplit de zéros la tranche secrète que vous lui passez
  une fois l'import réussi.
- La crate ne se compile plus qu'en `rlib` ; les builds WebAssembly sont
  passés dans la crate distincte `kyberlib-wasm`.
- La version minimale de Rust était 1.74 en 0.0.7 et est 1.89 depuis la
  0.0.11 ; la crate utilise l'édition 2021.

## De kyberlib 0.0.7 à 0.0.11

Les clés, chiffrés et secrets partagés ne changent pas, mais les versions
0.0.12 à 0.0.17 ont modifié l'API. Vérifiez ces points en passant à la
0.0.18 :

- **Les fonctionnalités de jeu de paramètres ont disparu (0.0.17).** Retirez
  `kyber512`, `kyber768` et `kyber1024` de `Cargo.toml` : un build qui en nomme
  une échoue à la résolution. Les fonctions libres historiques sont
  ML-KEM-768 ; utilisez l'API typée pour ML-KEM-512 et ML-KEM-1024.
- **`Uake` et `Ake` sont passés dans `kyberlib::hazmat::kex` (0.0.15)**,
  derrière la fonctionnalité `hazmat`, avec leurs constantes, leurs types de
  message et leurs macros.
- **Les types publics sont `#[non_exhaustive]` (0.0.15).** Les littéraux de
  structure et les `match` exhaustifs sur ces types ne compilent plus hors de
  la crate ; `Keypair` fait exception.
- **Les fonctionnalités `avx2` et `nasm` et la crate `kyberlib-asm` ont
  disparu (0.0.16).** Le backend AVX2 n'avait jamais compilé.
- **L'encapsulation vérifie la clé (0.0.12).** Une clé d'encapsulation dont
  les coefficients ne sont pas réduits modulo q est désormais rejetée avec
  `KyberLibError::InvalidKey`, comme l'exige la section 7.2 de FIPS 203, et
  `try_from_slice` sur une clé de décapsulation effectue le contrôle de
  hachage de la section 7.3.

La liste complète, version par version, se trouve dans le
[CHANGELOG.md](https://github.com/sebastienrousseau/kyberlib/blob/main/CHANGELOG.md).

## Depuis une autre crate ML-KEM en Rust

Le guide de migration du dépôt donne des extraits côte à côte pour
`RustCrypto/ml-kem`, `libcrux-ml-kem`, `pqcrypto-kyber` et `oqs`. Le côté
kyberlib est le même dans tous les cas :

```rust
use kyberlib::{KemCore, MlKem768};

let (dk, ek) = MlKem768::generate(&mut rng)?;
let (ct, ss_a) = ek.encapsulate(&mut rng)?;
let ss_b = dk.decapsulate(&ct);
```

Points à vérifier lors du changement :

- **La décapsulation ne renvoie pas de `Result`.** kyberlib applique le rejet
  implicite : un chiffré invalide donne un secret pseudo-aléatoire au lieu
  d'une erreur. Supprimez la gestion d'erreur autour de `decapsulate` au lieu
  de vous attendre à un échec.
- **L'aléa est fourni par l'appelant.** `generate` et `encapsulate` prennent
  un générateur qui implémente `rand_core::CryptoRng + RngCore` ; kyberlib
  n'en choisit pas.
- **Round 3 n'est pas FIPS 203.** Les clés et chiffrés d'une bibliothèque
  Kyber Round 3, comme `pqcrypto-kyber`, ne sont pas compatibles octet pour
  octet avec ML-KEM. Prévoyez de les régénérer.
- **Les types de clé sont nommés par jeu de paramètres** : `MlKem768EncapKey`,
  `MlKem768DecapKey` et `MlKem768Ciphertext`, de 1 184, 2 400 et 1 088
  octets.

Pour les lignes exactes à remplacer dans chaque bibliothèque, lisez
[docs/MIGRATION.md](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/MIGRATION.md)
dans le dépôt, et consultez la documentation de l'autre crate pour son API
actuelle.
