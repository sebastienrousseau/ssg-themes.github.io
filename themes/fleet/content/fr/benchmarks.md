---
name: "Corral"
short_name: "Corral"
title: "Performances : ce qui rend corralctl rapide, et ce qui a été mesuré | Corral"
description: "Les mesures de performances publiées pour corralctl, la manière dont elles ont été obtenues, et les réglages qui modifient la durée d'une exécution."
keywords: "performances corralctl, git clone rapide de nombreux dépôts, vitesse de recherche de symboles inter-dépôts"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "benchmarks"
schema: "page"
changefreq: "monthly"
eyebrow: "Performances"
headline: "Ce qui rend corralctl rapide"
lead: "Deux chiffres sont publiés, avec la manière dont ils ont été obtenus. Il n'existe pas encore de suite de benchmarks plus large, donc cette page n'affirme rien de plus."
---
## Qu'est-ce qui a été mesuré ?

- **Recherche de symboles inter-dépôts : de 6,9 s à 1,3 s** sur un espace de
  travail réel de 187 dépôts. L'essentiel du gain vient de la recherche en
  parallèle dans les dépôts plutôt que l'un après l'autre ; le reste, de la
  mise en cache des symboles extraits sous `$XDG_CACHE_HOME/corral/symbols`.
- **Synchronisation intelligente : des synchronisations de 10 à 50 fois plus
  rapides**, selon le README du projet, en évitant `git pull` pour chaque
  clone dont la forge ne signale aucun nouveau push. Le gain dépend du nombre
  de vos dépôts qui ont changé depuis la dernière exécution.

## Qu'est-ce qui modifie la durée d'une exécution ?

| Réglage | Effet |
| :--- | :--- |
| `--concurrency` | Davantage de workers clonent et récupèrent en même temps ; la valeur par défaut est 1 |
| `--no-sync` | Ne fait aucun pull, pour une exécution limitée au clonage |
| `--clone-depth` | Les clones superficiels transfèrent moins d'historique |
| `--api-request-timeout` | Limite la durée d'une requête à l'API de la forge (30 s par défaut) |

Le listage des dépôts d'un propriétaire est déjà parallèle : après la
première page, corralctl récupère jusqu'à cinq pages à la fois.
