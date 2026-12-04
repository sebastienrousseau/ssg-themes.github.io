---
name: "vrd"
short_name: "vrd"
title: "Sécurité : signalement, backends et garanties | vrd"
description: "Comment signaler une vulnérabilité dans vrd, pourquoi le générateur par défaut n'est pas fait pour les secrets, quand utiliser ChaCha20 et où le code unsafe est permis."
keywords: "sécurité vrd, aléatoire sûr Rust, ChaCha20 vrd, rng prévisible, signalement de vulnérabilité vrd"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "security"
schema: "page"
changefreq: "monthly"
eyebrow: "Sécurité"
headline: "Quel générateur pour quel usage"
lead: "vrd est rapide par défaut et sûr seulement quand vous le demandez. Cette page dit où passe la limite."
nav_security: "true"
---
## Comment signaler une vulnérabilité ?

En privé, par le
[signalement privé de vulnérabilités de GitHub](https://github.com/sebastienrousseau/vrd/security/advisories/new),
comme le demande la
[politique de sécurité](https://github.com/sebastienrousseau/vrd/security/policy)
de vrd. N'ouvrez pas de ticket public. La politique vise à accuser réception
d'un signalement sous 72 heures et à donner un calendrier de correction sous
une semaine. Si une version publiée est touchée, elle est retirée de
crates.io et une version corrigée suit sous 7 jours.

## Quel générateur utiliser pour des secrets ?

Seulement ChaCha20, avec la fonctionnalité `crypto` :

```rust
use vrd::Random;

let mut rng = Random::new_secure();     // ChaCha20, seeded by the OS
let token = rng.base64_token(32);       // 256 bits
```

Xoshiro256++, le Mersenne Twister, PCG32 et PCG64 sont des fonctions
déterministes de leur graine : qui voit assez de leur sortie peut prédire la
suite. Ne les utilisez pas pour des jetons de session, des clés d'API, des
liens de réinitialisation de mot de passe, des jetons CSRF, des nonces ou des
vecteurs d'initialisation. Le backend ChaCha20 de vrd enveloppe
`rand_chacha` du projet rand au lieu d'implémenter lui-même le chiffrement.

## Que ne garantit pas vrd ?

- **Une exécution en temps constant.** Les backends ne sont pas conçus pour
  résister aux canaux auxiliaires temporels, et le code de vrd n'a pas été
  audité sur ce point.
- **La sécurité cryptographique d'un autre backend que ChaCha20.**
- **Un audit externe.** vrd n'en a pas eu.

## Où le code unsafe est-il permis ?

La crate interdit le code `unsafe`. Le seul module autorisé à en utiliser est
`xoshiro_simd`, pour les intrinsèques NEON et AVX2 derrière la
fonctionnalité `simd`, avec un commentaire `SAFETY:` sur chaque bloc.

## Qu'est-ce qui est vérifié ?

- Fuzzing : six cibles cargo-fuzz couvrent l'initialisation de chaque
  backend, le remplissage de tableaux, les intervalles bornés et les suites
  quasi-aléatoires. Elles s'exécutent en local (`make fuzz-quick`), pas en
  CI.
- La CI construit le cœur `no_std` pour Cortex-M et WebAssembly, teste les
  fonctionnalités optionnelles sous Linux et le chemin SIMD sous Linux et
  macOS, et exécute `cargo audit`.
- `cargo deny` vérifie les licences et les avis de sécurité (`make deny`).

## Comment vérifier ce que j'ai téléchargé ?

Cargo enregistre dans `Cargo.lock` le SHA-256 de chaque crate qu'il
télécharge et le compare au registre. Pour comparer à la main :

```bash
curl -s https://crates.io/api/v1/crates/vrd/0.0.15 | jq -r '.version.checksum'
```

L'étiquette v0.0.15 est signée ; la crate et les fichiers de version ne sont
pas encore signés, et le fichier
[pkg/VERIFY.md](https://github.com/sebastienrousseau/vrd/blob/main/pkg/VERIFY.md)
du dépôt décrit la signature prévue.
