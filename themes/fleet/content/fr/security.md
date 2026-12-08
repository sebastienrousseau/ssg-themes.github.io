---
name: "Corral"
short_name: "Corral"
title: "Sécurité : comment corralctl protège votre espace de travail et vos identifiants | Corral"
description: "Le modèle de sécurité de corralctl : des identifiants tenus hors d'argv et de .git/config, un git non interactif, des suppressions qui refusent le travail non publié, un serveur MCP confiné, et des versions signées et reproductibles."
keywords: "sécurité corralctl, sécurité des identifiants git, confinement du serveur MCP, versions signées cosign, provenance SLSA"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "security"
schema: "page"
changefreq: "monthly"
eyebrow: "Sécurité"
headline: "Conçu pour limiter les dégâts d'une erreur"
lead: "corralctl s'exécute avec vos propres identifiants sur votre propre machine, son rôle est donc de limiter la portée d'une erreur : dans ses commandes, dans son serveur MCP et dans ses versions."
nav_security: "true"
---
## Comment mes identifiants sont-ils gérés ?

- **Jamais dans `argv` ni dans `.git/config`.** Le jeton GitHub est transmis
  à git sous forme d'un `http.extraheader` limité à `https://github.com/`,
  si bien qu'un sous-module hébergé ailleurs ne peut pas le voir.
- **Jamais dans les journaux.** Les erreurs de clonage omettent leurs
  arguments, pour qu'un jeton inclus dans une URL ne puisse pas atteindre un
  journal.
- **Jamais demandés.** Git s'exécute toujours de manière non interactive,
  donc une exécution sans surveillance échoue au lieu de rester bloquée sur
  une demande de mot de passe.

## corralctl peut-il supprimer mon travail ?

Uniquement les clones qui passent tous les contrôles. `prune` et l'outil de
suppression MCP refusent tout clone comportant des modifications dans
l'arbre de travail, des commits sur une branche qu'aucun dépôt distant ne
possède, des remises (stashes), des tags uniquement locaux, des fichiers
ignorés par git comme `.env` ou des bases de données locales, ou des
sous-modules avec des commits non publiés, et ils indiquent le motif de
chaque refus.

## Comment le serveur MCP est-il confiné ?

Il est en lecture seule par défaut, les écritures exigent
`--enable-mutations`, la suppression exige une seconde option et
l'approbation d'une personne pour chaque clone, et chaque chemin est vérifié
par rapport à une racine de confinement unique. La
[page du serveur MCP](/mcp-server/) donne le détail.

## Comment savoir qu'une version est authentique ?

- Les versions sont signées avec **cosign en mode keyless**.
- Chacune porte une **provenance de build SLSA** et un **SBOM CycloneDX**.
- Les builds utilisent `-trimpath` et un horodatage fixé par le commit, si
  bien que deux builds du même commit sont identiques à l'octet près.
- Chaque GitHub Action est figée par son SHA de commit, et `govulncheck`
  s'exécute à chaque push.

## Est-il testé par fuzzing ?

Oui, aux frontières qui analysent des entrées ou résolvent des chemins :
l'évaluation de l'arborescence, la normalisation des langages, l'analyse des
URL distantes et le contrôle de confinement. Les cibles de fuzzing
s'exécutent à chaque push. corralctl n'est pas inscrit à OSS-Fuzz.

<h2 id="who-else-has-checked-it">Qui d'autre l'a vérifié ?</h2>

Ces résultats proviennent des services eux-mêmes, consultés le 25 octobre
2026 :

| Contrôle | Résultat |
| :--- | :--- |
| [OpenSSF Best Practices](https://www.bestpractices.dev/projects/13455) | Badge « passing » |
| [OpenSSF Scorecard](https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/corralctl) | 8.3 sur 10 |
| [Official MCP Registry](https://registry.modelcontextprotocol.io/) | Référencé sous `io.github.sebastienrousseau/corral` |
| [Glama MCP directory](https://glama.ai/mcp/servers/sebastienrousseau/corralctl) | Référencé |

## Comment signaler une vulnérabilité ?

En privé, jamais dans un ticket public : suivez
[SECURITY.md](https://github.com/sebastienrousseau/corralctl/security/policy)
dans le dépôt. Pour ce site web, utilisez [GitHub private reporting](https://github.com/sebastienrousseau/ssg-themes.github.io/security/advisories/new).
