---
name: "jspassgen"
short_name: "jspassgen"
title: "Déclaration d'accessibilité | jspassgen"
description: "Comment jspassgen.com est conçu pour être accessible, comment il est vérifié à chaque compilation, et comment signaler un obstacle."
keywords: "accessibilité jspassgen, déclaration d'accessibilité"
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
lead: "jspassgen.com vise à être utilisable par tous, avec n'importe quel périphérique de saisie et n'importe quelle technologie d'assistance."
---
## Comment le site est-il conçu pour l'accessibilité ?

- Le site utilise le thème Prism avec des couleurs tirées du logo de
  jspassgen. Chaque paire de couleurs de texte est vérifiée à un rapport de
  contraste d'au moins 7:1, et les bordures et anneaux de focus à 3:1, en
  mode clair et sombre ; la compilation échoue si l'une d'elles est
  insuffisante.
- La navigation fonctionne sans JavaScript ; les menus sont des boutons de
  divulgation dont l'état déplié est annoncé, et la touche Échap les ferme.
- Chaque page comporte un lien d'évitement, un seul titre de niveau un et un
  attribut de langue.
- Les thèmes clair, sombre et système sont accessibles depuis l'en-tête.

## Comment est-il vérifié ?

Chaque compilation exécute la vérification des contrastes et l'audit du
générateur de site, qui inclut ses contrôles WCAG, et échoue si la barrière
qualité du générateur signale un problème.

## Comment signaler un obstacle ?

Écrivez à hello@jspassgen.com ou
[ouvrez un ticket](https://github.com/sebastienrousseau/jspassgen.github.io/issues)
en décrivant la page et le problème, et il sera corrigé.
