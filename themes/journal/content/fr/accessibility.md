---
name: "rlg"
short_name: "rlg"
title: "Déclaration d'accessibilité de rustlogs.com | rlg"
description: "Comment rustlogs.com est conçu pour être accessible, comment il est vérifié à chaque build, et comment signaler un obstacle."
keywords: "accessibilité rlg, déclaration d'accessibilité"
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
lead: "rustlogs.com vise à être utilisable par tous, avec n'importe quel périphérique d'entrée et n'importe quelle technologie d'assistance."
---
## Comment le site est-il conçu pour l'accessibilité ?

- Le site utilise son propre thème, construit sur Prism, avec des couleurs
  tirées du logo de rlg. Chaque paire de couleurs de texte est vérifiée à un
  rapport de contraste d'au moins 7:1, et les bordures et anneaux de focus à
  3:1, en mode clair comme en mode sombre ; le build échoue si l'une d'elles
  n'y parvient pas.
- La navigation fonctionne sans JavaScript ; les menus sont des boutons de
  divulgation dont l'état ouvert est annoncé, et la touche Échap les ferme.
- Chaque page a un lien d'évitement, un seul titre de niveau un et un
  attribut de langue.
- Les thèmes clair, sombre et système sont proposés dans l'en-tête.

## Comment est-il vérifié ?

Chaque build exécute le contrôle de contraste et l'audit du générateur de
site, qui comprend ses contrôles WCAG, et échoue si la barrière qualité du
générateur signale un problème.

## Comment signaler un obstacle ?

Utilisez le [formulaire de contact](/contact/) ou
[ouvrez un ticket](https://github.com/sebastienrousseau/rustlogs.github.io/issues)
en décrivant la page et le problème : il sera corrigé.
