---
name: "vrd"
short_name: "vrd"
title: "Questions fréquentes sur vrd | vrd"
description: "Réponses sur vrd : sécurité cryptographique, Mersenne Twister, version de Rust, exécutions reproductibles, threads, no_std, stabilité de la sortie et versions."
keywords: "faq vrd, vrd est-il sûr, vrd mersenne twister, msrv vrd, vrd no_std"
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
lead: "Les réponses courtes d'abord ; chacune renvoie, s'il y en a une, à la page qui donne le détail."
nav_faqs: "true"
---
## Qu'est-ce que vrd ?

vrd est une bibliothèque libre de génération de nombres aléatoires pour Rust. Elle utilise Xoshiro256++ par défaut et ajoute Mersenne Twister, PCG, ChaCha20 et des suites quasi-aléatoires derrière des fonctionnalités Cargo. Voir les [fonctionnalités](/features/).

## vrd est-il cryptographiquement sûr ?

Seulement avec la fonctionnalité `crypto` et `Random::new_secure()`, qui utilise ChaCha20. Le générateur Xoshiro256++ par défaut, le Mersenne Twister et PCG sont prévisibles et ne doivent pas servir pour des secrets. Voir la [page sécurité](/security/).

## vrd utilise-t-il encore le Mersenne Twister ?

Pas par défaut. Depuis 0.0.10, `Random::new()` utilise Xoshiro256++. Le Mersenne Twister reste disponible via `Random::new_mersenne_twister()` pour le code qui a besoin de la sortie exacte de MT19937. Voir le [guide de migration](/migration/).

## Quelle version de Rust me faut-il ?

Rust 1.89 ou plus récent, le minimum que déclare le manifeste de vrd depuis 0.0.15.

## Puis-je obtenir les mêmes nombres à chaque exécution ?

Oui. Initialisez le générateur avec `Random::from_u64_seed` ou `Random::from_seed` et il produit la même suite à chaque fois. Voir les [suites reproductibles](/features/#reproducible-sequences).

## Puis-je partager un générateur entre threads ?

Non. Un Random contient un état modifiable. Utilisez-en un par thread, chacun avec sa propre graine, ou dérivez des flux avec `split()` sur le backend par défaut.

## Fonctionne-t-il sans la bibliothèque standard ?

Oui. Sans les fonctionnalités par défaut, le cœur se construit sans std ni allocateur ; la CI le vérifie pour une cible Cortex-M et pour WebAssembly. Fournissez-y vous-même la graine.

## La sortie est-elle stable d'une version à l'autre ?

Le projet vise à garder la même sortie pour une graine entre deux versions correctives et liste tout changement, méthode par méthode, dans le CHANGELOG. Les versions 0.0.10 et 0.0.11 ont changé la sortie de int, uint, random_range et normal.

## Pourquoi 0.0.13 et 0.0.14 ne sont-elles pas sur crates.io ?

Elles ne faisaient que mettre à jour des dépendances et n'ont pas été publiées. 0.0.15, sur crates.io depuis le 1er décembre 2026, reprend ces mises à jour et a la même API que 0.0.12.

## Combien coûte-t-il, et sous quelle licence ?

Rien. vrd est un logiciel libre sous licence Apache 2.0 ou licence MIT, au choix.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Qu'est-ce que vrd ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "vrd est une bibliothèque libre de génération de nombres aléatoires pour Rust. Elle utilise Xoshiro256++ par défaut et ajoute Mersenne Twister, PCG, ChaCha20 et des suites quasi-aléatoires derrière des fonctionnalités Cargo."
      }
    },
    {
      "@type": "Question",
      "name": "vrd est-il cryptographiquement sûr ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Seulement avec la fonctionnalité crypto et Random::new_secure(), qui utilise ChaCha20. Le générateur Xoshiro256++ par défaut, le Mersenne Twister et PCG sont prévisibles et ne doivent pas servir pour des secrets."
      }
    },
    {
      "@type": "Question",
      "name": "vrd utilise-t-il encore le Mersenne Twister ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Pas par défaut. Depuis 0.0.10, Random::new() utilise Xoshiro256++. Le Mersenne Twister reste disponible via Random::new_mersenne_twister() pour le code qui a besoin de la sortie exacte de MT19937."
      }
    },
    {
      "@type": "Question",
      "name": "Quelle version de Rust me faut-il ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Rust 1.89 ou plus récent, le minimum que déclare le manifeste de vrd depuis 0.0.15."
      }
    },
    {
      "@type": "Question",
      "name": "Puis-je obtenir les mêmes nombres à chaque exécution ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui. Initialisez le générateur avec Random::from_u64_seed ou Random::from_seed et il produit la même suite à chaque fois."
      }
    },
    {
      "@type": "Question",
      "name": "Puis-je partager un générateur entre threads ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Non. Un Random contient un état modifiable. Utilisez-en un par thread, chacun avec sa propre graine, ou dérivez des flux avec split() sur le backend par défaut."
      }
    },
    {
      "@type": "Question",
      "name": "Fonctionne-t-il sans la bibliothèque standard ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Oui. Sans les fonctionnalités par défaut, le cœur se construit sans std ni allocateur ; la CI le vérifie pour une cible Cortex-M et pour WebAssembly. Fournissez-y vous-même la graine."
      }
    },
    {
      "@type": "Question",
      "name": "La sortie est-elle stable d'une version à l'autre ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Le projet vise à garder la même sortie pour une graine entre deux versions correctives et liste tout changement, méthode par méthode, dans le CHANGELOG. Les versions 0.0.10 et 0.0.11 ont changé la sortie de int, uint, random_range et normal."
      }
    },
    {
      "@type": "Question",
      "name": "Pourquoi 0.0.13 et 0.0.14 ne sont-elles pas sur crates.io ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Elles ne faisaient que mettre à jour des dépendances et n'ont pas été publiées. 0.0.15, sur crates.io depuis le 1er décembre 2026, reprend ces mises à jour et a la même API que 0.0.12."
      }
    },
    {
      "@type": "Question",
      "name": "Combien coûte-t-il, et sous quelle licence ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Rien. vrd est un logiciel libre sous licence Apache 2.0 ou licence MIT, au choix."
      }
    }
  ]
}
</script>
