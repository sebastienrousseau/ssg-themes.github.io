---
name: "Corral"
short_name: "Corral"
title: "Cas d'usage : de nombreux dépôts, des agents IA, la migration entre forges et les synchronisations sans surveillance | Corral"
description: "Quatre tâches que remplit corralctl : garder des centaines de dépôts clonés et à jour, donner aux agents de code IA l'espace de travail entier, répliquer entre forges, et lancer des synchronisations depuis cron ou systemd."
keywords: "cloner tous les dépôts github, gérer de nombreux dépôts git, MCP pour agents de code, migrer de github vers gitlab, synchronisation git cron"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "use-cases"
schema: "page"
changefreq: "monthly"
eyebrow: "Cas d'usage"
headline: "Quatre tâches que corralctl remplit bien"
lead: "Et, à la fin, les tâches pour lesquelles ce n'est pas le bon outil."
nav_use_cases: "true"
---
<h2 id="many-repositories">Garder des centaines de dépôts clonés et à jour</h2>

Si vous possédez ou travaillez sur des centaines de dépôts, la difficulté
n'est pas de les cloner une fois mais de garder les copies justes.
`corralctl clone <owner>` clone ce qui manque, met à jour ce qui a changé et
ignore le reste, si bien qu'une exécution quotidienne coûte peu.
`--concurrency` augmente le nombre de workers, et `--languages`,
`--visibility` et `--include-forks` restreignent ce qui est récupéré.

<h2 id="ai-coding-agents">Donner à un agent de code IA l'espace de travail entier</h2>

Un agent de code ne voit en général que le dépôt dans lequel il a été ouvert.
`corralctl mcp` expose chaque clone de la machine via le Model Context
Protocol, si bien que l'agent peut demander quel dépôt déclare un symbole,
chercher du code dans tous les dépôts, et lire la structure d'un dépôt avant
d'en ouvrir les fichiers. Il est en lecture seule sauf si vous l'activez
explicitement, et la suppression demande à une personne d'approuver chaque
clone. Voir la [page du serveur MCP](/mcp-server/).

<h2 id="moving-between-forges">Migrer ou répliquer entre forges</h2>

Clonez depuis GitHub, GitLab, Gitea, Forgejo, Codeberg ou Bitbucket, puis
lancez `corralctl sync --to <forge>` pour répliquer l'arborescence ordonnée
vers n'importe laquelle des autres, en préservant la visibilité de chaque
dépôt. Commencez par `--dry-run` pour voir chaque dépôt qui serait créé ou
poussé.

<h2 id="unattended-syncs">Lancer des synchronisations depuis cron ou systemd</h2>

corralctl exécute chaque appel git sans invite, si bien qu'une exécution sans
surveillance qui rencontre un problème d'identifiants échoue au lieu de
rester bloquée. Les résultats vont sur stdout en texte, JSON ou NDJSON, les
diagnostics sur stderr, et le code de sortie est non nul lorsqu'un dépôt a
échoué, ce dont un ordonnanceur a besoin pour déclencher une alerte.

## Quand ne pas utiliser corralctl

- **Pour une sauvegarde complète.** Il clone des copies de travail ; utilisez
  `git clone --mirror` ou un outil dédié pour des copies d'archive.
- **Pour une forge dont il ne sait pas lister les dépôts.** Les clones issus
  de n'importe quel hôte fonctionnent avec l'index et le serveur MCP, mais le
  listage des dépôts d'un propriétaire ne fonctionne que sur les six forges.
- **Si vos dépôts doivent rester où ils sont.** Son intérêt est une
  arborescence cohérente ; `--layout` peut reproduire la vôtre, ou un autre
  outil peut mieux convenir.
- **Pour l'intelligence de code.** Il trouve les déclarations, pas les
  références ni les types.
- **Sous Windows sans WSL.** Des binaires sont publiés, mais les tags Finder
  n'y ont aucun effet et il y est moins testé que sous macOS et Linux.

La [page comparative](/compare/) indique quel outil convient à chacune de ces
tâches.
