---
name: "jspassgen"
short_name: "jspassgen"
title: "Premiers pas avec jspassgen : installer et générer un premier mot de passe | jspassgen"
description: "Installez jspassgen avec npm ou lancez-le avec npx, générez un mot de passe et une phrase de passe, utilisez les préréglages et la génération en lot, et appelez-le depuis du code Node.js."
keywords: "premiers pas jspassgen, npx jspassgen, npm install jspassgen, générateur de mots de passe node"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "getting-started"
schema: "page"
changefreq: "monthly"
eyebrow: "Premiers pas"
headline: "Votre premier mot de passe avec jspassgen"
lead: "De rien d'installé à un mot de passe, une phrase de passe et un script qui les génère."
nav_docs: "true"
---
## De quoi ai-je besoin ?

Node.js 22 ou plus récent, la version que le paquet déclare dans `engines`.
La CI teste jspassgen sur Node.js 22 et 24.

## Comment le lancer sans l'installer ?

```bash
npx @sebastienrousseau/jspassgen -p quick
```

npx télécharge le paquet et l'exécute une fois. Relancez-le avec
`-p memorable` pour obtenir une phrase de passe de quatre mots.

## Comment installer la commande ?

```bash
npm install -g @sebastienrousseau/jspassgen
jspassgen -p secure
```

Le paquet installe la commande `jspassgen`. Il installe aussi
`password-generator`, un ancien alias de la même commande, pour que les
scripts qui utilisent l'ancien nom continuent de fonctionner.

## Comment choisir moi-même les détails ?

Indiquez le type, la longueur de chaque bloc, le nombre de blocs et le
séparateur :

```bash
jspassgen -t strong -l 16 -i 3 -s -
jspassgen -t memorable -i 5 -s .
```

Ajoutez `-c` pour copier le résultat dans le presse-papiers, ou `-a` pour
obtenir en plus un rapport d'audit. La [référence](/documentation/#command-line-options)
liste toutes les options.

## Comment en générer plusieurs à la fois ?

```bash
jspassgen -p quick -n 5 -f json
```

`-f` accepte `text`, `json`, `csv` et `yaml`.

## Comment l'appeler depuis du code ?

Installez le paquet dans votre projet :

```bash
npm install @sebastienrousseau/jspassgen
```

Importez ensuite l'export par défaut. C'est un module ES : utilisez donc
`import` dans un fichier `.mjs` ou dans un paquet avec `"type": "module"` :

```javascript
import PasswordGenerator from '@sebastienrousseau/jspassgen';

const password = await PasswordGenerator({
  type: 'strong',
  length: 20,
  iteration: 2,
  separator: '-',
});

console.log(password);
```

La [référence de l'API](/documentation/#library-api) présente le service
core, qui renvoie aussi l'entropie.
