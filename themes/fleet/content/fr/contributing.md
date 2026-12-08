---
name: "Corral"
short_name: "Corral"
title: "Contribuer à corralctl | Corral"
description: "Comment contribuer à corralctl : la chaîne d'outils nécessaire, les règles de branches et de pull requests, les commits signés avec sign-off, et les contrôles qu'une modification doit passer."
keywords: "contribuer à corralctl, développement corralctl, pull request corralctl"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "contributing"
schema: "page"
changefreq: "monthly"
eyebrow: "Contribuer"
headline: "Contribuer à corralctl"
lead: "Les contributions sont les bienvenues par pull request sur GitHub. Le guide complet est le fichier CONTRIBUTING.md du dépôt ; voici la version courte."
---
## De quoi ai-je besoin ?

Go 1.26 ou plus récent, Make et Git. `nix develop` fournit un shell avec tous
les outils qu'utilisent les contrôles de CI, figés par le `flake.lock` du
dépôt.

## Comment proposer une modification ?

1. Forkez et clonez le dépôt.
2. Créez une branche à partir de `main` et ouvrez la pull request vers `main`.
   Chaque workflow filtre sur les pull requests vers `main`, donc une pull
   request visant une autre branche ne déclenche aucune CI.
3. Effectuez votre modification, puis lancez `make format`, `make test` et
   `make build`.
4. Committez, poussez et ouvrez la pull request.

## De quoi une pull request a-t-elle besoin ?

- `make test` passe et `make build` réussit.
- Le README est mis à jour si le comportement a changé.
- Chaque commit est signé cryptographiquement.
- Chaque commit porte un sign-off Developer Certificate of Origin
  (`git commit -s`).

Lisez le [CONTRIBUTING.md](https://github.com/sebastienrousseau/corralctl/blob/main/CONTRIBUTING.md)
complet avant d'ouvrir une modification importante, et signalez les problèmes
de sécurité en privé comme décrit sur la [page sécurité](/security/).
