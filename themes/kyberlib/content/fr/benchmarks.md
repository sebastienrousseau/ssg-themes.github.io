---
name: "kyberlib"
short_name: "kyberlib"
title: "Temps de ML-KEM-768 et contrôle du temps constant | kyberlib"
description: "Les temps mesurés de kyberlib pour la génération de clés, l'encapsulation et la décapsulation ML-KEM-768, les résultats dudect et comment les reproduire."
keywords: "benchmark kyberlib, performances ML-KEM-768, vitesse ML-KEM Rust, dudect"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "benchmarks"
schema: "page"
changefreq: "monthly"
eyebrow: "Performances"
headline: "Combien de temps prend chaque opération"
lead: "Les mesures publiées dans le dépôt kyberlib, avec la machine et la version dont elles proviennent."
nav_docs: "true"
---
## Quelle est la vitesse de ML-KEM-768 ?

Voici les chiffres publiés dans le fichier
[docs/BENCHMARKS.md](https://github.com/sebastienrousseau/kyberlib/blob/main/docs/BENCHMARKS.md)
du dépôt, mesurés sur kyberlib 0.0.7 avec Criterion en mode rapide (une seule
fenêtre d'échantillonnage, sans graphiques), et pas remesurés depuis. Ce sont
les temps moyens par opération ; plus c'est bas, mieux c'est.

| Opération | API typée `KemCore` | Fonctions libres historiques |
| :--- | ---: | ---: |
| Génération de clés | 22,91 µs | 22,58 µs |
| Encapsulation | 20,91 µs | 18,19 µs |
| Décapsulation, chiffré valide | 19,93 µs | 19,85 µs |
| Décapsulation, chiffré altéré | non mesuré | 19,61 µs |

Un échange complet (génération de clés, encapsulation et décapsulation via
l'API typée) a pris 66,99 µs, soit environ 14 900 échanges par seconde sur un
cœur.

## Sur quelle machine ?

| | |
| :--- | :--- |
| **Processeur** | Apple M1 Pro (aarch64) |
| **Mémoire** | 16 Gio |
| **Système d'exploitation** | macOS 26.5 |
| **Chaîne d'outils** | rustc 1.95.0 |
| **Backend** | L'implémentation en Rust pur, la seule en dehors du backend optionnel `fips` |

Les chiffres seront différents sur une autre machine ou avec une autre
version. kyberlib n'a pas de backend SIMD : le code AVX2 du dépôt n'a jamais
compilé et a été supprimé en 0.0.16, et le SIMD est prévu via le backend
libcrux.

## La décapsulation est-elle en temps constant ?

Le dépôt la teste avec dudect, qui applique un test t de Welch à deux
distributions de temps ; une statistique supérieure à 10 suggère une fuite.

| Test | t le plus grand | Résultat |
| :--- | ---: | :--- |
| Chiffrés valides contre chiffrés invalides | environ 1,4 | Réussi |
| Chiffré correspondant contre chiffré d'une autre paire de clés | environ 1,8 | Réussi |

Les exécuteurs de CI sont trop bruyants pour ce test, donc le processus de
publication prévoit des exécutions complètes sur une machine calme avant
chaque version.

## Comment les reproduire ?

Depuis un clone du dépôt :

```bash
make bench                # Criterion benchmarks, with an HTML report
cargo xtask dudect quick  # the constant-time check, 5,000 samples per class
```
