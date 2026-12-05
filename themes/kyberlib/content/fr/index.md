---
name: "kyberlib"
short_name: "kyberlib"
title: "kyberlib : échange de clés post-quantique FIPS 203 ML-KEM pour Rust"
description: "kyberlib implémente FIPS 203 ML-KEM (512, 768 et 1024) en Rust pur, le KEM post-quantique normalisé à partir de CRYSTALS-Kyber, pour std, no_std et WebAssembly."
keywords: "kyberlib, ML-KEM, FIPS 203, CRYSTALS-Kyber, cryptographie post-quantique, Rust, encapsulation de clé, no_std, WebAssembly"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "index"
language: "fr-FR"
translation_key: "index"
schema: "page"
changefreq: "weekly"
eyebrow: "Bibliothèque Rust libre"
headline: "L'échange de clés post-quantique pour Rust, conforme à FIPS 203"
lead: "kyberlib implémente ML-KEM, le mécanisme d'encapsulation de clé que le NIST a normalisé à partir de CRYSTALS-Kyber, en Rust pur, et passe les 180 vecteurs de test ACVP du NIST."
---
## Qu'est-ce que kyberlib ?

kyberlib est une bibliothèque Rust libre et gratuite qui implémente **FIPS 203
ML-KEM**, le mécanisme d'encapsulation de clé post-quantique que le NIST a
publié en août 2024 comme forme normalisée de CRYSTALS-Kyber. Deux parties
l'utilisent pour s'accorder sur un secret partagé de 32 octets : le
destinataire génère une paire de clés, l'expéditeur encapsule un secret avec
la clé publique, et le destinataire décapsule le chiffré pour retrouver le
même secret. Elle prend en charge ML-KEM-512, ML-KEM-768 et ML-KEM-1024, se
compile avec ou sans la bibliothèque standard de Rust, et est distribuée sous
double licence Apache-2.0 ou MIT.

## CRYSTALS-Kyber ou ML-KEM ?

Les deux noms désignent la même famille, mais les octets diffèrent. Jusqu'à la
version 0.0.6, kyberlib implémentait CRYSTALS-Kyber Round 3. Depuis la 0.0.7,
elle implémente FIPS 203 ML-KEM, qui modifie le séparateur de domaine de la
génération de clés, le pré-hachage de l'encapsulation et la dérivation de la
clé de rejet. Les clés, chiffrés et secrets partagés de la 0.0.6 ne
fonctionnent pas avec la 0.0.7 ni les versions suivantes ; le
[guide de migration](/migration/) explique le changement.

## Puis-je l'utiliser en production ?

Lisez d'abord la [page sécurité](/security/). kyberlib est en version
antérieure à 1.0 et n'a pas encore fait l'objet d'un audit indépendant : la
version 1.0 ne sera pas publiée avant qu'un audit soit terminé et ses
constats corrigés. Elle n'est pas validée FIPS 140-3 et, en tant que crate en
Rust pur, ne peut pas l'être seule. La [FAQ](/faqs/) indique les autres cas où
une autre bibliothèque convient mieux aujourd'hui.

## Qui la développe ?

kyberlib est écrit par [Sebastien Rousseau](https://sebastienrousseau.com/)
et ses contributeurs. Le code source, le suivi des tickets et chaque version
sont sur [GitHub](https://github.com/sebastienrousseau/kyberlib) ; les crates
sont sur [crates.io](https://crates.io/crates/kyberlib). Pour en savoir plus,
consultez la [page à propos](/about/).
