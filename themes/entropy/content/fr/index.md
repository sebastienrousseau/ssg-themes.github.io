---
name: "vrd"
short_name: "vrd"
title: "vrd : un petit générateur aléatoire no_std pour Rust"
description: "vrd est un générateur de nombres aléatoires pour Rust : Xoshiro256++ par défaut, Mersenne Twister, PCG, ChaCha20 et quasi-aléatoire en option."
keywords: "vrd, générateur de nombres aléatoires Rust, Xoshiro256++, Mersenne Twister, PCG, ChaCha20, RNG no_std, quasi-aléatoire, Sobol, Halton"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "index"
language: "fr-FR"
translation_key: "index"
schema: "page"
changefreq: "weekly"
eyebrow: "Bibliothèque Rust libre"
headline: "Des nombres aléatoires pour Rust, des microcontrôleurs au Monte-Carlo"
lead: "vrd génère des nombres aléatoires avec Xoshiro256++ par défaut, et ajoute Mersenne Twister, PCG, ChaCha20 et des suites quasi-aléatoires quand vous en avez besoin."
---
## Qu'est-ce que vrd ?

vrd est une bibliothèque libre de génération de nombres aléatoires pour Rust.
Son type `Random` donne des entiers dans un intervalle, des flottants, des
booléens, des choix dans une tranche, des mélanges, des jetons et des
échantillons de quatre distributions. Le générateur par défaut est
Xoshiro256++, initialisé par le système d'exploitation ; des fonctionnalités
Cargo ajoutent un Mersenne Twister, PCG32 et PCG64, un générateur ChaCha20
pour les secrets, des remplissages d'octets SIMD et des suites
quasi-aléatoires. Il est publié sous double licence Apache-2.0 ou MIT.

## Puis-je l'utiliser pour des mots de passe et des jetons ?

Seulement avec la fonctionnalité `crypto` et `Random::new_secure()`. Le
générateur par défaut, comme les backends Mersenne Twister et PCG, n'est pas
cryptographiquement sûr : qui voit assez de sa sortie peut prédire la suite.
La [page sécurité](/security/) explique où passe la limite.

## A-t-il besoin de la bibliothèque standard ?

Non. Sans les fonctionnalités par défaut, le cœur se construit sans
bibliothèque standard ni allocateur, et la CI le vérifie pour une cible
Cortex-M et pour WebAssembly. La
[page des fonctionnalités](/features/#no-std-embedded-and-webassembly)
montre comment.

## Qui le fait ?

vrd est écrit par [Sebastien Rousseau](https://sebastienrousseau.com/) et
ses contributeurs. Le code source, le suivi des tickets et chaque version sont
sur [GitHub](https://github.com/sebastienrousseau/vrd) ; la crate est sur
[crates.io](https://crates.io/crates/vrd). Pour en savoir plus, lisez la
[page à propos](/about/).
