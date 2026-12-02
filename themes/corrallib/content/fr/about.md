---
name: "Corral"
short_name: "Corral"
title: "À propos de Corral et de son auteur, Sebastien Rousseau | Corral"
description: "Qui développe Corral, pourquoi corralctl existe, et les faits sur le projet : sa licence, son langage, ses versions et l'emplacement de son code source et de sa politique de sécurité."
keywords: "auteur de corral, sebastien rousseau, projet corralctl, licence corralctl"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "about"
schema: "page"
changefreq: "monthly"
eyebrow: "À propos"
headline: "À propos de Corral"
lead: "Corral est un projet libre de Sebastien Rousseau, conçu pour garder en ordre un grand nombre de dépôts sur une seule machine."
---
## Qui développe Corral ?

[Sebastien Rousseau](https://sebastienrousseau.com/) est responsable
paiements, avec 19 ans d'expérience dans la banque, basé à Londres. Il
développe des logiciels libres pour les paiements ISO 20022, la cryptographie
post-quantique et l'IA appliquée à la finance. corralctl est l'outil qu'il
utilise pour garder son propre espace de dépôts, répartis sur plusieurs
forges, cloné, à jour et consultable. Il est présent sur
[GitHub](https://github.com/sebastienrousseau) sous le nom sebastienrousseau.

## Le projet en bref

| | |
| :--- | :--- |
| **Binaire** | `corralctl` |
| **Langage** | Go, sans dépendance C |
| **Licence** | GNU General Public License v3.0 |
| **Premier commit** | Mars 2026 |
| **Dernière version** | [Versions sur GitHub](https://github.com/sebastienrousseau/corralctl/releases/latest) |
| **Code source** | [github.com/sebastienrousseau/corralctl](https://github.com/sebastienrousseau/corralctl) |
| **Manuel** | [doc.corrallib.com](https://doc.corrallib.com/) |
| **Politique de sécurité** | [SECURITY.md](https://github.com/sebastienrousseau/corralctl/security/policy) |
| **Contrôles indépendants** | Badge OpenSSF Best Practices « passing », Scorecard 8.3 (25 octobre 2026) ; voir [sécurité](/security/#who-else-has-checked-it) |

Le projet est antérieur à la version 1.0 et suit le versionnage sémantique. Il
considère comme incompatible tout changement de ce que corralctl fait à un
espace de travail, même lorsqu'aucune option ne change : une nouvelle
arborescence par défaut, un code de sortie différent, ou un refus qui devient
permissif.
