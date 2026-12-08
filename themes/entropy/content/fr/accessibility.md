---
name: "vrd"
short_name: "vrd"
title: "Déclaration d'accessibilité de vrdlib.com | vrd"
description: "Comment vrdlib.com est conçu pour être accessible, comment il est vérifié à chaque construction et comment signaler un obstacle."
keywords: "accessibilité vrd, déclaration d'accessibilité"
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
lead: "vrdlib.com vise à être utilisable par tous, avec tout périphérique de saisie et toute technologie d'assistance."
---
## Comment le site est-il conçu pour l'accessibilité ?

- Le site utilise son propre thème, construit sur Prism, avec des couleurs
  tirées du logo de vrd. Chaque paire de couleurs de texte est vérifiée à un
  rapport de contraste d'au moins 7:1, et les bordures et anneaux de focus à
  3:1, en mode clair et sombre ; la construction échoue si l'une d'elles est
  en dessous.
- La navigation fonctionne sans JavaScript ; les menus sont des boutons de
  divulgation dont l'état déplié est annoncé, et Échap les ferme.
- Chaque page a un lien d'évitement, un seul titre de niveau un et un
  attribut de langue.
- Les thèmes clair, sombre et système sont accessibles depuis l'en-tête.

## Comment est-il vérifié ?

Chaque construction exécute la vérification du contraste et l'audit du
générateur du site, qui comprend ses contrôles WCAG, et échoue si le
contrôle qualité du générateur signale un problème.

## Comment signaler un obstacle ?

Utilisez le [formulaire de contact](/contact/) ou
[ouvrez un ticket](https://github.com/sebastienrousseau/vrdlib.github.io/issues)
en décrivant la page et le problème, et il sera corrigé.
