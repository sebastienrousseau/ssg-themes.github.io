---
name: "kyberlib"
short_name: "kyberlib"
title: "Déclaration d'accessibilité | kyberlib"
description: "Comment kyberlib.com est conçu pour être accessible, comment il est vérifié à chaque construction et comment signaler un obstacle."
keywords: "accessibilité kyberlib, déclaration d'accessibilité"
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
lead: "kyberlib.com vise à être utilisable par tous, avec n'importe quel périphérique de saisie et n'importe quelle technologie d'assistance."
---
## Comment le site est-il conçu pour l'accessibilité ?

- Le site utilise son thème kyberlib, dérivé de Prism, avec des couleurs
  reprises du logo de kyberlib. Chaque paire de couleurs de texte est
  vérifiée à un rapport de contraste d'au moins 7:1, et les bordures et
  anneaux de focus à 3:1, en mode clair comme en mode sombre ; la
  construction échoue si l'une d'elles n'y parvient pas.
- La navigation fonctionne sans JavaScript ; les menus sont des boutons de
  divulgation dont l'état déplié est annoncé, et Échap les ferme.
- Chaque page comporte un lien d'évitement, un seul titre de premier niveau
  et un attribut de langue.
- Les thèmes clair, sombre et système sont disponibles depuis l'en-tête.

## Comment est-il vérifié ?

Chaque construction exécute le contrôle de contraste et l'audit du
générateur de site, qui comprend ses contrôles WCAG, et échoue si le
contrôle qualité du générateur signale un problème.

## Comment signaler un obstacle ?

Utilisez le [formulaire de contact](/contact/) ou
[ouvrez un ticket](https://github.com/sebastienrousseau/kyberlib.github.io/issues)
en décrivant la page et le problème, et il sera corrigé.
