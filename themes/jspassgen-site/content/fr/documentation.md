---
name: "jspassgen"
short_name: "jspassgen"
title: "Référence de la CLI et de l'API | jspassgen"
description: "Référence de jspassgen : chaque option et préréglage de la ligne de commande, l'export par défaut, le service core, les points d'entrée du paquet et les adaptateurs Node.js et Web Crypto."
keywords: "référence jspassgen, options cli jspassgen, api jspassgen, createService, NodeCryptoRandom"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "documentation"
schema: "page"
changefreq: "monthly"
eyebrow: "Référence"
headline: "Options de la ligne de commande et API de la bibliothèque"
lead: "Tout ce qu'expose le paquet 0.0.24, vérifié d'après son code source."
nav_docs: "true"
---
## Options de la ligne de commande

```text
jspassgen [options]
```

| Option | Rôle |
| :--- | :--- |
| `-p, --preset <name>` | Utiliser un préréglage : `quick`, `secure`, `memorable`, `quantum`, `diceware` ou `pronounceable` |
| `-t, --type <type>` | Type de mot de passe : `strong`, `base64`, `memorable`, `quantum-resistant`, `diceware`, `honeyword`, `pronounceable` ou `custom` |
| `-l, --length <n>` | Longueur de chaque bloc |
| `-i, --iteration <n>` | Nombre de blocs, de mots ou de syllabes |
| `-s, --separator <char>` | Séparateur entre les blocs |
| `-c, --clipboard` | Copier le résultat dans le presse-papiers |
| `-a, --audit` | Afficher un rapport d'audit de sécurité avec le résultat |
| `--learn` | Afficher les options explicites qu'un préréglage représente |
| `-n, --count <n>` | Nombre de mots de passe à générer |
| `-f, --format <format>` | Format de sortie pour la génération en lot : `text`, `json`, `csv` ou `yaml` |
| `--allowed-chars <chars>` | Jeux nommés ou caractères littéraux pour `custom` |
| `--forbidden-chars <chars>` | Caractères à exclure de `custom` |
| `--reveal` | Signaler le vrai mot de passe dans la sortie `honeyword` |
| `--interactive` | Lancer la configuration guidée |
| `-h, --help` | Afficher l'aide |

Sans préréglage, indiquez `-t`, `-i` et `-s` ; `-l` vaut 16 par défaut. La
[page des fonctionnalités](/features/#presets) liste ce que règle chaque
préréglage.

## API de la bibliothèque

L'export par défaut génère un mot de passe à partir d'un objet de
configuration et le renvoie sous forme de chaîne :

```javascript
import PasswordGenerator from '@sebastienrousseau/jspassgen';

const password = await PasswordGenerator({
  type: 'strong',
  length: 20,
  iteration: 2,
  separator: '-',
});
```

## Le paquet core

`createService` construit un générateur autour d'une source d'aléa que vous
fournissez. `generate` renvoie un objet contenant le mot de passe et, sur
demande, son entropie et un niveau de sécurité :

```javascript
import { createService } from '@sebastienrousseau/jspassgen/core';
import { NodeCryptoRandom } from '@sebastienrousseau/jspassgen/adapters/node';

const service = createService({}, { randomGenerator: new NodeCryptoRandom() });

const result = await service.generate({
  type: 'quantum-resistant',
  length: 43,
  includeEntropy: true,
});

console.log(result.password);
console.log(`Entropy: ${result.entropy} bits (${result.securityLevel})`);
```

Ceci affiche un mot de passe de 43 caractères et `Entropy: 258 bits (EXCELLENT)`.

## Points d'entrée du paquet

La table `exports` du paquet rend ces chemins publics ; les autres fichiers
du paquet ne peuvent pas être importés.

| Chemin d'import | Contenu |
| :--- | :--- |
| `@sebastienrousseau/jspassgen` | L'export par défaut ci-dessus, avec des déclarations TypeScript |
| `@sebastienrousseau/jspassgen/core` | Le cœur indépendant de la plateforme : `createService`, générateurs, ports |
| `@sebastienrousseau/jspassgen/adapters/node` | Les adaptateurs Node.js, dont `NodeCryptoRandom` |
| `@sebastienrousseau/jspassgen/workers` | Un pool de Web Workers pour générer en parallèle |

L'adaptateur pour navigateur, qui utilise `crypto.getRandomValues`, se
trouve dans le dépôt sous `src/adapters/web/`.
