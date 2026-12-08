---
name: "jspassgen"
short_name: "jspassgen"
title: "Contribuer à jspassgen | jspassgen"
description: "Comment signaler un bogue, proposer une fonctionnalité ou envoyer une modification à jspassgen : préparer le dépôt, lancer les tests et les linters, et ouvrir une pull request."
keywords: "contribuer à jspassgen, développement de jspassgen, tests de jspassgen"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "contribute"
schema: "page"
changefreq: "monthly"
eyebrow: "Contribuer"
headline: "Contribuer à jspassgen"
lead: "Les rapports de bogues, les corrections de documentation et le code sont tous les bienvenus."
---
## Comment signaler un bogue ou demander une fonctionnalité ?

[Ouvrez un ticket](https://github.com/sebastienrousseau/jspassgen/issues/new/choose) avec les étapes pour reproduire le problème, ce que
vous attendiez et ce qui s'est passé, ainsi que votre version de Node.js et
votre système d'exploitation. Signalez plutôt les problèmes de sécurité par
e-mail, comme l'explique la
[page sécurité](/security/#how-do-i-report-a-vulnerability).

## Comment préparer le dépôt ?

```bash
git clone https://github.com/sebastienrousseau/jspassgen.git
cd jspassgen
npm install
```

## Comment vérifier une modification ?

```bash
npm test             # tests with coverage
npm run lint         # ESLint
npm run verify:core  # the core package imports nothing from outside
```

## Comment envoyer une modification ?

Forkez le dépôt, faites votre modification sur une branche, lancez les
vérifications ci-dessus et ouvrez une pull request vers la branche `main`.
Gardez le paquet core sans dépendances : il doit fonctionner partout où les
ports sont fournis.

## Et ce site web ?

Le code source du site se trouve dans
[jspassgen.github.io](https://github.com/sebastienrousseau/jspassgen.github.io).
Les corrections y sont les bienvenues, sous forme de tickets ou de pull
requests.
