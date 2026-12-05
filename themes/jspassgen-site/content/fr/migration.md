---
name: "jspassgen"
short_name: "jspassgen"
title: "Migrer du paquet jspassgen vers @sebastienrousseau/jspassgen | jspassgen"
description: "jspassgen est passé au nom npm avec portée @sebastienrousseau/jspassgen dans la version 0.0.20. Comment changer la commande, la dépendance et les imports."
keywords: "migration jspassgen, @sebastienrousseau/jspassgen, jspassgen déprécié, renommage de paquet npm"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "migration"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "Passer à @sebastienrousseau/jspassgen"
lead: "La version 0.0.20 a changé le nom du paquet et ajouté une table exports. Les commandes n'ont pas changé."
nav_migration: "true"
---
## Qu'est-ce qui a changé ?

Depuis la version 0.0.20, jspassgen est publié sur npm sous le nom `@sebastienrousseau/jspassgen`. Le paquet
sans portée `jspassgen` s'arrête à la 0.0.19 et est marqué comme déprécié,
avec le message « Moved to @sebastienrousseau/jspassgen. Install that instead. »

## Comment mettre à jour la commande ?

```bash
npm uninstall -g jspassgen
npm install -g @sebastienrousseau/jspassgen
```

La commande `jspassgen` et ses options sont les mêmes. L'ancien alias
`password-generator` de la même commande est toujours installé.

## Comment mettre à jour un projet ?

```bash
npm uninstall jspassgen
npm install @sebastienrousseau/jspassgen
```

Modifiez ensuite les chemins d'import :

| Avant | Après |
| :--- | :--- |
| `import PasswordGenerator from 'jspassgen'` | `import PasswordGenerator from '@sebastienrousseau/jspassgen'` |
| `'jspassgen/core'` ou `'@jspassgen/core'` | `'@sebastienrousseau/jspassgen/core'` |

## Qu'est-ce qui a changé d'autre dans la 0.0.20 ?

Le paquet dispose désormais d'une table `exports`. Ses points d'entrée
publics sont la racine, `core`, `adapters/node` et `workers` ; la
[référence](/documentation/#package-entry-points) les liste. Les imports
d'autres fichiers situés en profondeur dans le paquet ne se résolvent plus :
déplacez donc tout import de ce type vers l'un de ces points d'entrée.
