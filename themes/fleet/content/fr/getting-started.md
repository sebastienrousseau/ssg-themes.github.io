---
name: "Corral"
short_name: "Corral"
title: "Bien démarrer : installer corralctl et ranger vos dépôts | Corral"
description: "Installez corralctl avec mise, Homebrew, l'AUR, Nix ou go install, connectez-vous à GitHub, puis clonez et rangez tous vos dépôts avec une seule commande."
keywords: "installer corralctl, corralctl homebrew, démarrage rapide corralctl, cloner tous les dépôts github"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "getting-started"
schema: "page"
changefreq: "monthly"
eyebrow: "Bien démarrer"
headline: "Installez corralctl et rangez vos dépôts"
lead: "Il vous faut git 2.30 ou plus récent. L'installation tient en une commande, tout comme votre premier espace de travail ordonné."
nav_docs: "true"
---
## Installation

Choisissez la méthode qui correspond à votre façon de gérer vos outils.

**mise (macOS et Linux)**

```bash
mise use -g github:sebastienrousseau/corralctl
```

**Homebrew (macOS)**

```bash
brew install sebastienrousseau/tap/corralctl
```

**Arch Linux (AUR)**

```bash
yay -S corralctl-bin
```

**Nix (toute plateforme)**

```bash
nix profile install github:sebastienrousseau/corralctl
```

**Chaîne d'outils Go**

```bash
go install github.com/sebastienrousseau/corralctl/cmd/corralctl@latest
```

Un binaire construit avec `go install` indique `dev` comme version ; utilisez
une version publiée si vous avez besoin de `--version`. Sous Linux, vous
pouvez aussi installer les paquets `.deb` ou `.rpm` joints à chaque
[version](https://github.com/sebastienrousseau/corralctl/releases/latest).

## Démarrage rapide

```bash
# Sign in to the GitHub CLI once (or set GITHUB_TOKEN)
gh auth login

# Clone and organise every repository you own
corralctl clone my-username
```

Par défaut, les clones arrivent sous `~/Code`, dans `Public/`, `Private/` et
`Forks/`, puis par langage. Relancez plus tard la même commande et elle ne
clonera que les nouveautés et ne mettra à jour que ce qui a changé.

## Et ensuite

| Commande | Effet |
| :--- | :--- |
| `corralctl plan <owner>` | Prévisualise une exécution sans toucher au disque |
| `corralctl status` | Dresse l'inventaire des clones et de leur état |
| `corralctl exec "<cmd>"` | Exécute une commande dans chaque clone |
| `corralctl sync --to <forge>` | Réplique l'arborescence vers une autre forge |
| `corralctl prune <owner>` | Supprime les clones disparus en amont, en refusant le travail non publié |
| `corralctl mcp` | Sert l'espace de travail aux agents IA |

Les autres forges se choisissent avec `--forge`, par exemple
`corralctl my-group --forge gitlab`. La liste complète des commandes et des
options se trouve dans la [référence des commandes](/documentation/), et
`man corralctl` fonctionne hors ligne une fois l'outil installé.
