---
name: "jspassgen"
short_name: "jspassgen"
title: "Questions fréquentes sur jspassgen | jspassgen"
description: "Réponses sur jspassgen : ce que c'est, le nom du paquet, les versions de Node.js, le caractère aléatoire des mots de passe, l'entropie, la résistance quantique, les honeywords, le navigateur et la licence."
keywords: "faq jspassgen, jspassgen est-il sûr, version de node pour jspassgen, jspassgen résistant au quantique"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "faqs"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Questions fréquentes"
lead: "Des réponses courtes d'abord ; chacune renvoie à la page détaillée lorsqu'elle existe."
nav_faqs: "true"
---
## Qu'est-ce que jspassgen ?

Un générateur de mots de passe et de phrases de passe libre et gratuit pour
Node.js, utilisable en ligne de commande ou importé comme bibliothèque. Voir
les [fonctionnalités](/features/).

## De quel paquet npm s'agit-il ?

`@sebastienrousseau/jspassgen`, depuis la version 0.0.20. Le paquet sans portée `jspassgen` est
déprécié à la 0.0.19 ; voir le [guide de migration](/migration/).

## Quelles versions de Node.js prend-il en charge ?

Node.js 22 ou plus récent. La CI teste sur Node.js 22 et 24.

## Les mots de passe sont-ils vraiment aléatoires ?

Chaque caractère et chaque mot proviennent de `crypto` de Node.js, avec un
échantillonnage par rejet pour qu'aucun caractère ne soit favorisé. Voir la
[page sécurité](/security/).

## De combien d'entropie ai-je besoin ?

Cela dépend de ce que protège le mot de passe et de la façon dont il est
stocké. jspassgen affiche l'entropie de chaque résultat pour que vous
puissiez comparer : quatre mots EFF font environ 52 bits, et le préréglage
`quick`, quatre blocs de 14 caractères, fait 336 bits.

## Le type résistant au quantique est-il un algorithme différent ?

Non. Il utilise la même source d'aléa et le même alphabet que `strong`,
dimensionnés pour porter au moins 256 bits ; le préréglage `quantum` donne
258 bits. Voir les
[types de mots de passe](/features/#eight-password-types).

## Qu'est-ce qu'un honeyword ?

Un mot de passe leurre stocké à côté du vrai, de sorte qu'une connexion avec
le leurre révèle le vol d'une base de mots de passe. jspassgen génère
l'ensemble ; voir les [honeywords](/features/#honeywords).

## Puis-je l'utiliser dans un navigateur ?

Oui. Une version web est publiée depuis le dépôt sur
[docs.jspassgen.com](https://docs.jspassgen.com/),
et le paquet core fonctionne avec l'adaptateur Web Crypto du dépôt.

## jspassgen est-il un gestionnaire de mots de passe ?

Non. Il ne stocke et ne synchronise rien. Utilisez-le pour créer des mots de
passe, et un gestionnaire de mots de passe pour les conserver.

## Sous quelle licence est-il distribué ?

Apache-2.0 ou MIT, au choix. Voir les [conditions](/terms/).
