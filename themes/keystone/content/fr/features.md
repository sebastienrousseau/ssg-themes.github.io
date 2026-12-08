---
name: "jspassgen"
short_name: "jspassgen"
title: "Fonctionnalités : types de mots de passe, préréglages, estimations d'entropie et honeywords | jspassgen"
description: "Ce que fait jspassgen : huit types de mots de passe, six préréglages, une estimation d'entropie pour chaque résultat, des ensembles de leurres honeywords, une génération en lot en JSON, CSV ou YAML, et un cœur sans dépendances."
keywords: "fonctionnalités jspassgen, types de mots de passe, diceware EFF, honeywords, entropie, préréglages, json csv yaml"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Fonctionnalités"
headline: "Ce que fait jspassgen, et où il s'arrête"
lead: "Chaque section indique ce qu'est la fonctionnalité, comment l'utiliser et ce qu'elle ne couvre pas."
nav_features: "true"
---
## Huit types de mots de passe

**Choisissez le type avec `-t`.** Tous les types puisent dans la même source
d'aléa ; ils diffèrent par ce qu'ils y puisent.

| Type | Ce que vous obtenez | Exemple |
| :--- | :--- | :--- |
| `strong` | Des blocs de caractères aléatoires tirés d'un alphabet de 64 caractères : `A-Z`, `a-z`, `0-9`, `+` et `/` | `-t strong -l 16 -i 3 -s -` |
| `base64` | Le même alphabet de 64 caractères, pour les jetons et les secrets d'API | `-t base64 -l 32 -i 1 -s -` |
| `memorable` | Des mots de la grande liste de mots EFF | `-t memorable -i 4 -s -` |
| `diceware` | Des mots de la même liste EFF, six par défaut dans son préréglage | `-p diceware` |
| `quantum-resistant` | Des caractères de l'alphabet de 64 caractères, avec un avertissement en dessous de 256 bits | `-p quantum` |
| `pronounceable` | Des syllabes consonne-voyelle-voyelle-consonne | `-p pronounceable` |
| `custom` | Des caractères tirés de jeux nommés ou des caractères littéraux que vous choisissez | `-t custom --allowed-chars "UPPERCASE,DIGITS" -l 16 -i 1 -s -` |
| `honeyword` | Un ensemble de mots de passe dont un seul est réel et les autres des leurres | `-t honeyword -l 12 -i 4 -s -` |

`-l` règle la longueur de chaque bloc, `-i` le nombre de blocs, de mots ou de
syllabes, et `-s` le séparateur entre eux. Les jeux nommés pour
`--allowed-chars` sont `UPPERCASE`, `LOWERCASE`, `DIGITS`, `SPECIAL`,
`HEX_UPPERCASE` et `HEX_LOWERCASE` ; `--forbidden-chars` retire des
caractères, par exemple des caractères ressemblants comme `0O1I`.

Le type résistant au quantique doit son nom à sa taille, pas à un algorithme
différent : il utilise le même alphabet que `strong`, et avertit lorsque le
résultat porterait moins de 256 bits. Son préréglage utilise 43 caractères,
soit 258 bits.

## Préréglages

**Un préréglage fixe le type, la longueur, le nombre et le séparateur en une seule option.**

| Préréglage | Type | Forme |
| :--- | :--- | :--- |
| `-p quick` | `strong` | Quatre blocs de 14 caractères, reliés par `-` |
| `-p secure` | `strong` | Quatre blocs de 16 caractères, sans séparateur |
| `-p memorable` | `memorable` | Quatre mots, reliés par `-` |
| `-p diceware` | `diceware` | Six mots, reliés par `-` |
| `-p quantum` | `quantum-resistant` | Un bloc de 43 caractères |
| `-p pronounceable` | `pronounceable` | Trois syllabes, reliées par `-` |

Ajoutez `--learn` à un préréglage pour afficher les options explicites qu'il
représente, afin de pouvoir les ajuster.

## Une estimation d'entropie pour chaque résultat

**jspassgen affiche l'entropie de chaque mot de passe en bits, avec une
note de robustesse.** Le chiffre est calculé à partir des paramètres du
générateur : le nombre de bits par choix (log2 de la taille de l'alphabet ou
de la liste de mots) multiplié par le nombre de choix. Un caractère de
l'alphabet de 64 caractères vaut 6 bits, et un mot de la liste EFF de
7 776 mots environ 12,9 bits : quatre mots font donc environ 52 bits.

Cela mesure la façon dont le mot de passe a été produit, pas son apparence :
on suppose qu'un attaquant connaît le type et les paramètres, et le résultat
ne vaut que ce que vaut la source d'aléa qui le sous-tend.

## Honeywords

**`-t honeyword` génère un ensemble de mots de passe ressemblants, dont un
seul est réel.** `-i` règle la taille de l'ensemble, au moins deux ;
`--reveal` indique lequel est réel :

```text
honeyword decoy set
total: 4 (1 real, 3 decoys)

 1. PFyQNtPZYZUK [DECOY]
 2. aM8DZZT9An/j [REAL]
 3. V74LQY36KlkY [DECOY]
 4. PAeJC0t4EyNX [DECOY]
```

Les honeywords sont la technique décrite par Ari Juels et Ronald L. Rivest en
2013 : un serveur stocke les leurres à côté du vrai mot de passe, et une
connexion avec un leurre montre que la base de mots de passe a été volée.
jspassgen génère l'ensemble ; la détection de la connexion revient au
système qui le stocke.

## Génération en lot en JSON, CSV et YAML

**`-n` génère plusieurs mots de passe à la fois et `-f` choisit le format :**
`text`, `json`, `csv` ou `yaml`. Chaque enregistrement contient le mot de
passe, son type, sa longueur, son nombre, son séparateur et sa robustesse :

```bash
jspassgen -p quick -n 10 -f csv
```

## Source d'aléa cryptographique

**Chaque caractère et chaque mot proviennent de `crypto` de Node.js.**
L'adaptateur Node.js utilise `crypto.randomBytes` et `crypto.randomInt`.
Lorsque la taille de l'alphabet ne divise pas 256, il écarte les octets
supérieurs au plus grand multiple de la taille de l'alphabet, une technique
appelée échantillonnage par rejet, pour qu'aucun caractère ne soit plus
probable qu'un autre. L'adaptateur pour navigateur utilise l'API Web Crypto,
`crypto.getRandomValues`.

## Un cœur sans dépendances

**Les générateurs résident dans `packages/core`, qui n'a aucune dépendance.**
Il reçoit sa source d'aléa, sa liste de mots, son horloge, son journaliseur
et son stockage en paramètres (des « ports »), de sorte que le même code de
génération s'exécute derrière l'outil en ligne de commande et dans le
navigateur. Une tâche de CI vérifie que le cœur n'importe aucun module
intégré de Node.js ni aucun paquet externe. Le paquet publié lui-même dépend de
`chalk`, `clipboardy` et `commander` pour la ligne de commande.

## Copie dans le presse-papiers

**`-c` copie le mot de passe dans le presse-papiers** au lieu de seulement
l'afficher, à l'aide de `clipboardy`. Si aucun presse-papiers n'est
disponible, jspassgen affiche un avertissement et affiche quand même le mot
de passe.

## Mode interactif

**`--interactive` vous guide à travers les choix** dans le terminal et
génère le mot de passe à la fin. Lancé sans option dans un terminal, il
propose la même configuration guidée.
