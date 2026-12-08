---
name: "jspassgen"
short_name: "jspassgen"
title: "jspassgen : générateur de mots de passe et de phrases de passe pour Node.js"
description: "jspassgen génère des mots de passe et des phrases de passe à partir de la source d'aléa cryptographique de la plateforme, en outil en ligne de commande et en bibliothèque Node.js, avec huit types de génération et une estimation d'entropie pour chaque résultat."
keywords: "jspassgen, générateur de mots de passe, générateur de phrases de passe, diceware, liste de mots EFF, honeywords, Node.js, npm, CLI"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "index"
language: "fr-FR"
translation_key: "index"
schema: "page"
changefreq: "weekly"
eyebrow: "Générateur de mots de passe libre"
headline: "Des mots de passe et des phrases de passe robustes depuis votre terminal ou votre code"
lead: "jspassgen tire chaque caractère et chaque mot de crypto de Node.js, propose huit sortes de secrets, des chaînes aléatoires aux phrases de passe de mots EFF, et vous indique l'entropie de chacun."
---
## Qu'est-ce que jspassgen ?

jspassgen est un générateur de mots de passe et de phrases de passe libre et
gratuit pour Node.js. Il s'exécute en tant que commande `jspassgen` et en
tant que module ES que vous pouvez importer. Il produit huit
sortes de secrets, des blocs de caractères aléatoires aux phrases de passe
composées de mots de la liste EFF, tire son aléa de `crypto` de Node.js, et
indique une estimation d'entropie en bits pour chaque résultat. Il est
distribué sous double licence Apache-2.0 ou MIT.

## Quel paquet installer ?

`@sebastienrousseau/jspassgen`. Depuis la version 0.0.20, jspassgen est publié sous ce nom
avec portée ; le paquet sans portée `jspassgen` s'arrête à la 0.0.19 et est
déprécié. Les commandes sont inchangées. Le [guide de migration](/migration/)
explique le changement.

```bash
npx @sebastienrousseau/jspassgen -p quick
```

## Que ne fait-il pas ?

jspassgen génère des secrets ; il ne les stocke pas, ne les hache pas, ne
les synchronise pas et ne les envoie pas. Conservez ce qu'il génère dans un
gestionnaire de mots de passe, et hachez les mots de passe sur le serveur
avec une fonction de dérivation de clé. La [page sécurité](/security/)
expose ce contre quoi il protège et ne protège pas.

## Puis-je l'utiliser dans un navigateur ?

Le dépôt jspassgen publie aussi une version web sur
[docs.jspassgen.com](https://docs.jspassgen.com/).
Dans le code, les générateurs résident dans un paquet core qui reçoit sa
source d'aléa en paramètre, et le dépôt fournit pour lui un adaptateur Web
Crypto ; voir la [référence de l'API](/documentation/#the-core-package).

## Qui le développe ?

jspassgen est écrit par [Sebastien Rousseau](https://sebastienrousseau.com/).
Le code source, le suivi des tickets et chaque version se trouvent sur
[GitHub](https://github.com/sebastienrousseau/jspassgen) ; le paquet est sur [npm](https://www.npmjs.com/package/@sebastienrousseau/jspassgen). Pour en savoir plus, consultez la
[page À propos](/about/).
