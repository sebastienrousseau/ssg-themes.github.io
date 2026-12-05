---
name: "audioanalyser"
short_name: "audioanalyser"
title: "Déclaration d'accessibilité | Audio Analyser"
description: "Comment le site d'Audio Analyser est conçu pour être accessible, comment il est vérifié à chaque construction et comment signaler un obstacle."
keywords: "accessibilité audio analyser, déclaration d'accessibilité"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "accessibility"
schema: "page"
changefreq: "monthly"
eyebrow: "Accessibilité"
headline: "Déclaration d'accessibilité"
lead: "Ce site vise à être utilisable par tout le monde, avec n'importe quel périphérique de saisie et n'importe quelle technologie d'assistance."
---
## Comment le site est-il conçu pour l'accessibilité ?

- Le site utilise le thème Prism, avec des couleurs tirées du logo d'Audio
  Analyser. Chaque paire de couleurs de texte est vérifiée à un rapport de
  contraste d'au moins 7:1, et les bordures et anneaux de focus à 3:1, en
  mode clair comme en mode sombre ; la construction échoue si l'un d'eux
  est insuffisant.
- La navigation fonctionne sans JavaScript ; les menus sont des boutons de
  divulgation dont l'état déplié est annoncé, et la touche Échap les ferme.
- Chaque page a un lien d'évitement, un seul titre de niveau un et un
  attribut de langue.
- Les thèmes clair, sombre et système sont disponibles depuis l'en-tête.

## Comment est-il vérifié ?

Chaque construction exécute la vérification des contrastes et l'audit du
générateur de site, qui comprend ses vérifications WCAG, et échoue si la
barrière de qualité du générateur signale un problème.

## Comment signaler un obstacle ?

Utilisez le [formulaire de contact](/contact/) ou
[ouvrez un ticket](https://github.com/sebastienrousseau/audioanalyser.github.io/issues) en décrivant la page et le problème, et il
sera corrigé.
