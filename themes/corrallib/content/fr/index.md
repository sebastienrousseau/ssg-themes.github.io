---
name: "Corral"
short_name: "Corral"
title: "Corral : cloner et ranger tous vos dépôts"
description: "corralctl clone vos dépôts depuis GitHub, GitLab, Gitea, Forgejo, Codeberg et Bitbucket dans une arborescence locale ordonnée, les tient à jour et les sert aux agents de code IA via MCP."
keywords: "corralctl, cloner tous les dépôts, organiser des dépôts git, espace multi-dépôts, serveur MCP, miroir de forge git"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "index"
language: "fr-FR"
translation_key: "index"
schema: "page"
changefreq: "weekly"
eyebrow: "Outil libre en ligne de commande"
headline: "Clonez et rangez tous vos dépôts"
lead: "corralctl clone vos dépôts depuis six forges dans une arborescence prévisible, les tient à jour et permet aux agents de code IA de les interroger tous à la fois."
---
## Qu'est-ce que corralctl ?

corralctl est un outil en ligne de commande et un serveur MCP libres et
gratuits, écrits en Go et publiés sous licence GNU General Public License
v3.0. À partir d'un nom de propriétaire, il liste ses dépôts sur GitHub,
GitLab, Gitea, Forgejo, Codeberg ou Bitbucket, clone ceux qui manquent sur
votre machine, met à jour ceux qui ont changé, et range chaque clone sous
`Public/`, `Private/` ou `Forks/`, puis par langage. Corral est le projet ;
`corralctl` est le binaire que vous lancez.

## En quoi diffère-t-il d'un script de clonage ?

Une boucle sur `git clone` copie les dépôts une fois. corralctl les garde
justes ensuite :

- **Il converge.** Relancé, il ne clone que les nouveautés, ne met à jour que
  ce qui a reçu des commits depuis le dernier passage, et ne touche pas au
  reste.
- **Il prévisualise.** `corralctl plan` montre ce qu'un passage ferait, sans
  rien modifier.
- **Il refuse avant de supprimer.** `corralctl prune` retire les clones qui
  n'existent plus en amont, mais refuse tout clone qui contient du travail
  non validé, non poussé, remisé ou ignoré par git.
- **Il ne se limite pas à une forge.** Il clone depuis six hébergeurs, et
  `corralctl sync` réplique l'arborescence ordonnée vers eux.

## Qui le développe ?

Corral est écrit et maintenu par
[Sebastien Rousseau](https://sebastienrousseau.com/), responsable paiements
avec 19 ans d'expérience bancaire, qui conçoit des outils libres pour la
finance et pour les développeurs. Le code source, le suivi des tickets et
chaque version signée sont sur
[GitHub](https://github.com/sebastienrousseau/corralctl).
