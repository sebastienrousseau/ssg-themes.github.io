---
name: "kyberlib"
short_name: "kyberlib"
title: "Questions fréquentes sur kyberlib | kyberlib"
description: "Réponses sur kyberlib : ML-KEM face à CRYSTALS-Kyber, le choix d'un jeu de paramètres, FIPS 140-3, l'audit, no_std, JavaScript, TLS hybride et la licence."
keywords: "faq kyberlib, ML-KEM ou Kyber, kyberlib FIPS 140-3, audit kyberlib, kyberlib wasm"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "faqs"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Questions fréquentes"
lead: "Les réponses courtes d'abord ; chacune renvoie à la page détaillée quand elle existe."
nav_faqs: "true"
---
## Qu'est-ce que kyberlib ?

kyberlib est une bibliothèque Rust libre et gratuite qui implémente FIPS 203 ML-KEM, le mécanisme d'encapsulation de clé post-quantique normalisé à partir de CRYSTALS-Kyber, avec les jeux de paramètres ML-KEM-512, ML-KEM-768 et ML-KEM-1024. Voir les [fonctionnalités](/features/).

## kyberlib est-il identique à CRYSTALS-Kyber ?

Pas octet pour octet. Jusqu'à la 0.0.6, kyberlib implémentait CRYSTALS-Kyber Round 3 ; depuis la 0.0.7, elle implémente FIPS 203 ML-KEM, et les clés et chiffrés des deux ne sont pas compatibles. Le [guide de migration](/migration/) explique la mise à jour.

## Quel jeu de paramètres choisir ?

ML-KEM-768, de catégorie de sécurité NIST 3, est le choix par défaut et celui qu'utilise l'hybride X25519MLKEM768. ML-KEM-512 a des clés plus petites en catégorie 1, et ML-KEM-1024 atteint la catégorie 5. Les trois partagent une même API ; leurs tailles figurent dans le [guide de l'API](/documentation/#parameter-sets).

## kyberlib est-il validé FIPS 140-3 ?

Non. Une crate en Rust pur ne peut pas être validée seule. kyberlib passe les vecteurs de test ACVP du NIST pour FIPS 203, ce qui n'est pas un certificat CMVP. La fonctionnalité `fips` exécute ML-KEM dans le module FIPS d'AWS-LC pour les charges de travail qui exigent un module validé ; voir [FIPS 140-3](/security/#fips-140-3).

## kyberlib a-t-il été audité ?

Pas encore. La version 1.0 ne sera pas publiée avant qu'un audit indépendant soit terminé et ses constats corrigés. Les documents destinés à l'audit sont listés sur la [page sécurité](/security/#has-it-been-audited).

## Fonctionne-t-il sans la bibliothèque standard ?

Oui. Avec les fonctionnalités par défaut désactivées, le cœur se compile pour les cibles `no_std` qui fournissent `alloc`. Vous fournissez votre propre générateur de nombres aléatoires.

## Puis-je l'utiliser depuis JavaScript ?

Oui, via la crate [kyberlib-wasm](/features/#webassembly), qui enveloppe ML-KEM-768 avec wasm-bindgen. Elle est publiée sur crates.io et se compile avec `wasm-pack` ; il n'y a pas de paquet npm.

## Prend-il en charge l'échange de clés hybride pour TLS ?

Oui. La crate `kyberlib-hybrid` du dépôt implémente X25519MLKEM768, SecP256r1MLKEM768 et SecP384r1MLKEM1024 selon `draft-ietf-tls-ecdhe-mlkem-05`, vérifiés face à rustls, ainsi que le KEM X-Wing. Elle reste non publiée sur crates.io jusqu'à l'audit indépendant.

## Existe-t-il un outil en ligne de commande ?

Non. kyberlib n'est qu'une bibliothèque, et un outil en ligne de commande n'est pas prévu pour la version 1.0.

## Combien coûte-t-il, et sous quelle licence ?

Rien. kyberlib est un logiciel libre sous licence Apache 2.0 ou licence MIT, au choix.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "inLanguage": "fr-FR",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Qu'est-ce que kyberlib ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "kyberlib est une bibliothèque Rust libre et gratuite qui implémente FIPS 203 ML-KEM, le mécanisme d'encapsulation de clé post-quantique normalisé à partir de CRYSTALS-Kyber, avec les jeux de paramètres ML-KEM-512, ML-KEM-768 et ML-KEM-1024."
      }
    },
    {
      "@type": "Question",
      "name": "kyberlib est-il identique à CRYSTALS-Kyber ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Pas octet pour octet. Jusqu'à la 0.0.6, kyberlib implémentait CRYSTALS-Kyber Round 3 ; depuis la 0.0.7, elle implémente FIPS 203 ML-KEM, et les clés et chiffrés des deux ne sont pas compatibles."
      }
    },
    {
      "@type": "Question",
      "name": "Quel jeu de paramètres choisir ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "ML-KEM-768, de catégorie de sécurité NIST 3, est le choix par défaut et celui qu'utilise l'hybride X25519MLKEM768. ML-KEM-512 a des clés plus petites en catégorie 1, et ML-KEM-1024 atteint la catégorie 5. Les trois partagent une même API."
      }
    },
    {
      "@type": "Question",
      "name": "kyberlib est-il validé FIPS 140-3 ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Non. Une crate en Rust pur ne peut pas être validée seule. kyberlib passe les vecteurs de test ACVP du NIST pour FIPS 203, ce qui n'est pas un certificat CMVP. La fonctionnalité fips exécute ML-KEM dans le module FIPS d'AWS-LC pour les charges de travail qui exigent un module validé."
      }
    },
    {
      "@type": "Question",
      "name": "kyberlib a-t-il été audité ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Pas encore. La version 1.0 ne sera pas publiée avant qu'un audit indépendant soit terminé et ses constats corrigés."
      }
    },
    {
      "@type": "Question",
      "name": "Fonctionne-t-il sans la bibliothèque standard ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui. Avec les fonctionnalités par défaut désactivées, le cœur se compile pour les cibles no_std qui fournissent alloc. Vous fournissez votre propre générateur de nombres aléatoires."
      }
    },
    {
      "@type": "Question",
      "name": "Puis-je l'utiliser depuis JavaScript ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui, via la crate kyberlib-wasm, qui enveloppe ML-KEM-768 avec wasm-bindgen. Elle est publiée sur crates.io et se compile avec wasm-pack ; il n'y a pas de paquet npm."
      }
    },
    {
      "@type": "Question",
      "name": "Prend-il en charge l'échange de clés hybride pour TLS ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui. La crate kyberlib-hybrid du dépôt implémente X25519MLKEM768, SecP256r1MLKEM768 et SecP384r1MLKEM1024 selon draft-ietf-tls-ecdhe-mlkem-05, vérifiés face à rustls, ainsi que le KEM X-Wing. Elle reste non publiée sur crates.io jusqu'à l'audit indépendant."
      }
    },
    {
      "@type": "Question",
      "name": "Existe-t-il un outil en ligne de commande ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Non. kyberlib n'est qu'une bibliothèque, et un outil en ligne de commande n'est pas prévu pour la version 1.0."
      }
    },
    {
      "@type": "Question",
      "name": "Combien coûte-t-il, et sous quelle licence ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Rien. kyberlib est un logiciel libre sous licence Apache 2.0 ou licence MIT, au choix."
      }
    }
  ]
}
</script>
