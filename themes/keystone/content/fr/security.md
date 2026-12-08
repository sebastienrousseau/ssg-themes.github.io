---
name: "jspassgen"
short_name: "jspassgen"
title: "Sécurité : source d'aléa, périmètre et signalement des vulnérabilités | jspassgen"
description: "Comment jspassgen obtient son aléa, ce contre quoi il protège et ne protège pas, comment stocker ce qu'il génère, et comment signaler une vulnérabilité."
keywords: "sécurité jspassgen, csprng, crypto.randomBytes, échantillonnage par rejet, signaler une vulnérabilité"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "security"
schema: "page"
changefreq: "monthly"
eyebrow: "Sécurité"
headline: "Ce que jspassgen protège, et ce qu'il vous laisse"
lead: "Un générateur de mots de passe n'a qu'une tâche : créer des secrets qu'un attaquant ne peut pas deviner. Cette page explique comment jspassgen s'y prend et où sa tâche s'arrête."
nav_security: "true"
---
## D'où vient l'aléa ?

Du système d'exploitation, via `crypto` de Node.js : `crypto.randomBytes`
et `crypto.randomInt` dans l'adaptateur Node.js, et `crypto.getRandomValues`
de l'API Web Crypto dans l'adaptateur pour navigateur. Les caractères sont
choisis par échantillonnage par rejet, de sorte que chaque caractère de
l'alphabet est équiprobable.

## Quelle est la robustesse d'un mot de passe généré ?

Celle de son entropie, que jspassgen affiche avec chaque résultat : environ
6 bits par caractère avec l'alphabet de 64 caractères et environ 12,9 bits
par mot avec la liste EFF. Ce chiffre suppose que l'attaquant sait comment
le mot de passe a été généré ; il ne repose pas sur le secret des
paramètres. La [page des fonctionnalités](/features/#an-entropy-estimate-for-every-result)
explique le calcul.

## Que ne fait pas jspassgen ?

- **Il ne stocke pas les mots de passe.** Conservez-les dans un gestionnaire de mots de passe.
- **Il ne hache pas les mots de passe.** Un serveur qui stocke des mots de
  passe doit les hacher avec une fonction de dérivation de clé comme
  Argon2id, scrypt ou bcrypt ; jspassgen ne fait ni l'un ni l'autre.
- **Il n'envoie rien sur le réseau.** La génération est locale.
- **Il ne détecte pas les fuites.** Un ensemble de honeywords n'est utile
  que si le système qui le stocke émet une alerte lors d'une connexion avec
  un leurre.

## Et le presse-papiers ?

`-c` écrit le mot de passe dans le presse-papiers du système, où les autres
programmes de la machine peuvent le lire. Depuis la 0.0.22, jspassgen le
vide au bout de 45 secondes si le presse-papiers contient encore ce mot de
passe ; les versions jusqu'à la 0.0.21 ne le vidaient jamais
([GHSA-w3f5-33xf-fq99](https://github.com/sebastienrousseau/jspassgen/security/advisories/GHSA-w3f5-33xf-fq99)). Collez le mot de passe avant ce délai, ou videz
vous-même le presse-papiers plus tôt.

## Comment signaler une vulnérabilité ?

Écrivez à **hello@jspassgen.com**, l'adresse indiquée dans la
[politique de sécurité](https://github.com/sebastienrousseau/jspassgen/security/policy) de jspassgen, avec une description, les étapes pour
reproduire le problème et son impact. N'ouvrez pas de ticket public pour une
vulnérabilité. Les coordonnées lisibles par machine se trouvent dans
[/.well-known/security.txt](/.well-known/security.txt).
