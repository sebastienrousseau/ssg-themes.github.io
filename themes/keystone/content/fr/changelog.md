---
name: "jspassgen"
short_name: "jspassgen"
title: "Journal des modifications : versions récentes de jspassgen | jspassgen"
description: "Ce qui a changé dans les versions récentes de jspassgen, d'après le CHANGELOG du dépôt jspassgen : la provenance de compilation de la 0.0.24, les corrections CodeQL et de documentation de la 0.0.23, les corrections du vidage du presse-papiers et de l'historique web en mémoire, la correction de la liste de mots web, le kit de conformité, le passage à @sebastienrousseau/jspassgen et la table exports."
keywords: "journal des modifications jspassgen, notes de version jspassgen, jspassgen 0.0.24"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "changelog"
schema: "page"
changefreq: "monthly"
eyebrow: "Journal des modifications"
headline: "Versions récentes"
lead: "Un résumé du CHANGELOG de jspassgen. Le fichier complet, avec chaque version, se trouve dans le dépôt."
---
## 0.0.24, 21 novembre 2026

- **Provenance de compilation :** chaque version porte désormais la
  provenance de compilation SLSA de ses fichiers, signée via Sigstore, sous
  la forme `jspassgen-0.0.24.intoto.jsonl`. Vérifiez un téléchargement avec
  `gh attestation verify <file> --repo sebastienrousseau/jspassgen`.
- **Une seule archive partout :** la version est compilée par la CI à partir
  du tag signé, et l'archive jointe à la version GitHub est celle que sert
  npm.
- **Aucun changement d'API :** le paquet expose la même API que la 0.0.23.

## 0.0.23, 20 novembre 2026

- **Empreinte du presse-papiers :** le processus détaché qui vide le
  presse-papiers reçoit désormais une empreinte scrypt salée du mot de passe
  au lieu d'un condensé SHA-256 non salé, de sorte qu'une empreinte divulguée
  est coûteuse à casser par force brute.
- **Messages de journal traités comme des données :** le journaliseur
  Node.js et la vérification d'entropie affichent un `%` dans un message tel
  quel, au lieu de l'interpréter comme un code de format.
- **Fichiers de stockage réservés au propriétaire :** le stockage de
  fichiers Node.js écrit des fichiers que seul leur propriétaire peut lire
  (mode 0600).
- **Vérification de l'origine du worker :** le worker de mots de passe
  ignore un message qui indique une origine autre que la sienne.
- **Analyse statique et tests de propriétés :** CodeQL s'exécute à chaque
  modification, et des tests de propriétés fast-check vérifient les contrats
  des générateurs. Chaque membre de la suite dispose désormais de tests de
  fuzzing ou de propriétés.
- **Politique de sécurité exacte :** `SECURITY.md` propose le signalement
  privé de vulnérabilités de GitHub et ne revendique plus une couverture
  complète ni un audit dont il n'existe aucune trace.

## 0.0.22, 18 novembre 2026

- **Vidage du presse-papiers :** `--clipboard` promettait d'effacer le mot
  de passe copié au bout de 45 secondes, mais l'effacement ne s'exécutait
  jamais, car le processus se terminait avant. Un processus détaché s'en
  charge désormais : il ne reçoit qu'un condensé SHA-256 du mot de passe et
  vide le presse-papiers au bout de 45 secondes s'il contient encore ce mot
  de passe
  ([GHSA-w3f5-33xf-fq99](https://github.com/sebastienrousseau/jspassgen/security/advisories/GHSA-w3f5-33xf-fq99)).
- **Historique web en mémoire :** la version web conservait les cinq
  derniers mots de passe générés dans `localStorage` en clair, où ils
  survivaient à la session du navigateur. L'historique n'est désormais
  conservé qu'en mémoire, et l'ancienne clé `jspassgen_history` est
  supprimée
  ([GHSA-mhc2-hmv6-4fc9](https://github.com/sebastienrousseau/jspassgen/security/advisories/GHSA-mhc2-hmv6-4fc9)).
- **Adaptateurs Node.js :** `createNodeAdapters()` levait `ReferenceError` à
  chaque appel, et `adapters/node` n'exportait pas la liste de mots EFF. Il
  exporte désormais `EFFDicewareDictionary`, et `createNodeAdapters()`
  fonctionne et l'inclut sous le nom `dictionary`.
- **Métadonnées du cœur :** le `package.json` du cœur dans le paquet npm
  déclare désormais `Apache-2.0 OR MIT`, Node.js 22 et la version de la
  suite, au lieu de MIT seul, Node.js 18 et 0.0.1.
- **Nom de la commande :** la ligne d'usage, les bannières et les conseils
  indiquent `jspassgen` ; `password-generator` fonctionne toujours comme
  ancien alias.
- **OpenSSF Scorecard :** un workflow Scorecard publie désormais des
  résultats chaque semaine et à chaque push sur `main`, de sorte que le badge
  du README dispose de données.

## 0.0.21, 18 novembre 2026

- **Liste de mots web :** la version web et le Web Worker construisaient le
  cœur sans dictionnaire, si bien que les mots de passe `memorable`
  provenaient d'une liste provisoire de 48 mots alors que leur robustesse
  était annoncée pour la liste EFF de 7 776 mots, et `diceware` échouait.
  Tous deux chargent désormais la liste EFF, et le cœur calcule l'entropie
  des mots d'après la taille de la liste qui lui est fournie
  ([GHSA-8q9w-f94p-vxg8](https://github.com/sebastienrousseau/jspassgen/security/advisories/GHSA-8q9w-f94p-vxg8)).
  La ligne de commande et le service Node.js n'étaient pas concernés.
- **Kit de conformité :** `conformance/` contient les vecteurs que tout
  portage de jspassgen doit reproduire, générés à partir du cœur ; la suite
  de tests échoue en cas de dérive.
- **Workflow de publication :** le workflow démarre lorsqu'une version est
  publiée plutôt que créée. La version 0.0.20 a d'abord été créée en
  brouillon, ce qui ne démarre aucun workflow : la 0.0.20 n'a donc pas été
  publiée sur GitHub Packages.
- **Dépendances :** commander ^15.1.0 ; des overrides npm imposent
  `minimatch` ^11.0.1 et `glob` ^14.0.2, et le fichier de verrouillage passe
  `serialize-javascript` à 7.1.4, ce qui résout leurs alertes Dependabot.

## 0.0.20, 23 octobre 2026

- **Nouveau nom de paquet :** publié sous `@sebastienrousseau/jspassgen`. Le paquet sans portée `jspassgen`
  s'arrête à la 0.0.19 et est déprécié. Voir le
  [guide de migration](/migration/).
- **Table exports :** la racine, `core`, `adapters/node` et `workers` sont
  les points d'entrée publics ; les imports profonds d'autres fichiers ne se
  résolvent plus.
- **Workflow de publication :** à partir de la 0.0.21, les versions npm sont
  préparées via la publication de confiance (trusted publishing) avec
  provenance et approuvées par un mainteneur. La 0.0.20 a été publiée à la
  main, sans provenance.
- **Sécurité :** `markdown-it` est contraint à `^14.3.3` pour qu'aucune
  version faisant l'objet d'un avis publié ne puisse être résolue.

## 0.0.18 et 0.0.19, 10 octobre 2026

- Corrections du workflow de publication pour la publication sur npm et
  GitHub Packages.

## 0.0.12, 9 octobre 2026

- `--allowed-chars` et `--forbidden-chars` pour le type `custom`, et
  `--reveal` pour les ensembles de honeywords.
- Le paquet core et les déclarations TypeScript sont inclus dans le paquet
  publié.
- Échantillonnage aléatoire plus rapide dans l'adaptateur Node.js, qui tire
  les octets aléatoires par lots avec échantillonnage par rejet.

Le [CHANGELOG complet](https://github.com/sebastienrousseau/jspassgen/blob/main/CHANGELOG.md) couvre chaque version
depuis la 0.0.1 en avril 2022.
