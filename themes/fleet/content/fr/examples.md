---
name: "Corral"
short_name: "Corral"
title: "Exemples : forges, profils, exec, réplication et sortie JSON | Corral"
description: "Des commandes corralctl à copier-coller pour GitLab, Codeberg et Gitea auto-hébergé, les profils multi-propriétaires, l'exécution d'une commande dans chaque clone, la réplication avec simulation préalable, et une sortie exploitable par machine."
keywords: "exemples corralctl, cloner un groupe gitlab, cloner des dépôts codeberg, git exec sur tous les dépôts, répliquer github vers gitlab"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "examples"
schema: "page"
changefreq: "monthly"
eyebrow: "Exemples"
headline: "Des commandes corralctl à copier"
lead: "Chaque exemple est une vraie commande tirée de la documentation de corralctl. Remplacez les noms de propriétaires par les vôtres."
nav_docs: "true"
---
## Cloner depuis d'autres forges que GitHub

```bash
corralctl my-group --forge gitlab
corralctl my-user --forge codeberg
corralctl my-org --forge gitea --forge-url https://git.example.com
corralctl my-workspace --forge bitbucket
```

## Choisir les dépôts avant de cloner

```bash
corralctl -i my-username
```

## Exécuter une commande dans chaque clone

```bash
corralctl exec "git status -s" --languages go,rust --visibility private
```

## Répliquer vers deux autres forges, en prévisualisant d'abord

```bash
export GITLAB_TOKEN=...
export GITEA_TOKEN=...
corralctl sync --to gitlab --to gitea@https://git.example.com --dry-run
corralctl sync --to gitlab --to gitea@https://git.example.com
```

## Conserver votre structure de dossiers existante

```bash
corralctl my-org --layout "OWNER/NAME"
```

`OWNER` et `NAME` désignent les variables de modèle `.Owner` et `.Name` ; la
[page des fonctionnalités](/features/#organised-layout) les liste toutes.

## Résultats exploitables par machine

```bash
corralctl my-username --output json --log-level error > repos.json
```

## Entretien

```bash
corralctl status --base-dir ~/Code
corralctl doctor ~/Code --prune-worktrees
corralctl prune my-username --dry-run
```
