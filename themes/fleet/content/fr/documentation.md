---
name: "Corral"
short_name: "Corral"
title: "Référence des commandes : commandes et options de corralctl | Corral"
description: "Chaque sous-commande de corralctl, les options qui modifient une exécution, les options de synchronisation, les profils multi-propriétaires, et où trouver le manuel complet et la référence de l'API Go."
keywords: "commandes corralctl, options corralctl, options de synchronisation corralctl, profils corralctl, manuel corralctl"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "documentation"
schema: "page"
changefreq: "monthly"
eyebrow: "Référence des commandes"
headline: "Commandes et options de corralctl"
lead: "Les commandes que vous utiliserez, les options qui modifient leur comportement, et où trouver le reste."
nav_docs: "true"
---
## Commandes

| Commande | Effet |
| :--- | :--- |
| `corralctl clone <owner>` | Clone ce qui manque et met à jour ce qui est périmé, dans l'arborescence ordonnée |
| `corralctl plan <owner>` | Prévisualise cette réconciliation sans toucher au disque |
| `corralctl status` | Dresse l'inventaire des clones locaux et de leur état |
| `corralctl doctor <dir>` | Audite l'hygiène de l'espace de travail, les worktrees, le budget disque et les tags Finder |
| `corralctl prune <owner>` | Supprime les clones qui n'existent plus en amont, en refusant ceux qui contiennent du travail non publié |
| `corralctl adopt <dir>` | Trouve les dépôts locaux non suivis et les rattache à une forge |
| `corralctl exec "<cmd>"` | Exécute une commande dans chaque clone |
| `corralctl sync --to <forge>` | Réplique l'arborescence ordonnée vers d'autres forges |
| `corralctl profile <name>` | Lance un profil multi-propriétaires enregistré |
| `corralctl mcp` | Sert l'espace de travail aux agents IA |

`corralctl <owner>` seul équivaut à `corralctl clone <owner>`.

## Options qui modifient une exécution

| Option | Défaut | Effet |
| :--- | :--- | :--- |
| `--base-dir` | `$HOME/Code` | Répertoire racine des clones |
| `--concurrency`, `-c` | `1` | Nombre de workers |
| `--dry-run`, `-n` | désactivé | Montre ce qui se passerait, sans rien modifier |
| `--protocol`, `-p` | `https` | Clone via `https` ou `ssh` |
| `--forge` | `github` | `gitlab`, `gitea`, `forgejo`, `codeberg` ou `bitbucket` |
| `--visibility` | `all` | `public` ou `private` uniquement |
| `--languages` | | Langages à inclure, séparés par des virgules |
| `--include-forks` | activé | Inclut les forks, sous `Forks/` |
| `--include-archived` | activé | Inclut les dépôts archivés |
| `--no-sync` / `--force-sync` | désactivé | Ne jamais faire de pull, ou toujours en faire |
| `--interactive`, `-i` | désactivé | Choisir les dépôts dans le tableau de bord du terminal |
| `--output` | `text` | `text`, `json` ou `ndjson` |
| `--log-level` | `info` | Diagnostics sur stderr : `error`, `warn`, `info`, `debug` |

Les résultats vont sur stdout et les diagnostics sur stderr, si bien que
`--output json` reste exploitable dans un pipe, aussi bavarde que soit
l'exécution.

## Identifiants

GitHub utilise un jeton explicite, puis `GITHUB_TOKEN`, puis la CLI `gh`. Les
autres forges lisent `GITLAB_TOKEN`, `GITEA_TOKEN`, `FORGEJO_TOKEN`,
`CODEBERG_TOKEN` ou `BITBUCKET_TOKEN`, chacun étant aussi accepté avec un
préfixe `CORRAL_`.

## Profils multi-propriétaires

Les profils se trouvent dans `~/.config/corral/config.json` et se lancent avec
`corralctl profile <name>`. Un profil définit ses propriétaires, son
répertoire de base, sa concurrence et, si besoin, sa propre forge, de sorte
qu'une seule configuration couvre des propriétaires sur plusieurs hôtes.

## Documentation complète

- **Manuel utilisateur :** [doc.corrallib.com](https://doc.corrallib.com/)
- **Pages de manuel :** `man corralctl`, et une par sous-commande, par exemple `man corralctl-mcp`
- **Référence des paquets Go :** [pkg.go.dev](https://pkg.go.dev/github.com/sebastienrousseau/corralctl)
- **Code source et README :** [GitHub](https://github.com/sebastienrousseau/corralctl)
