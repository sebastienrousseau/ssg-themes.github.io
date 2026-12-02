---
name: "Corral"
short_name: "Corral"
title: "Déclaration d'accessibilité | Corral"
description: "Comment corrallib.com est conçu pour être accessible, comment il est vérifié à chaque construction, et comment signaler un obstacle."
keywords: "accessibilité corrallib, déclaration d'accessibilité"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "fr-FR"
translation_key: "accessibility"
schema: "page"
changefreq: "monthly"
eyebrow: "Accessibilité"
headline: "Déclaration d'accessibilité"
lead: "corrallib.com se veut utilisable par tous, avec n'importe quel périphérique de saisie et n'importe quelle technologie d'assistance."
---
## Comment le site est-il conçu pour l'accessibilité ?

- Le site utilise le thème Prism, dont les paires de couleurs sont vérifiées
  à un rapport de contraste de 7:1 pour le texte et de 3:1 pour les autres
  éléments, en mode clair comme en mode sombre.
- La navigation fonctionne sans JavaScript ; les menus sont des boutons de
  divulgation dont l'état déplié est annoncé, et la touche Échap les ferme.
- Chaque page comporte un lien d'évitement, un seul titre de niveau un et un
  attribut de langue.
- Les thèmes clair, sombre et système sont disponibles depuis l'en-tête.

## Comment est-il vérifié ?

Chaque construction exécute l'audit du générateur de site, qui comprend ses
contrôles WCAG, et la construction échoue si le contrôle qualité du
générateur signale un problème.

## Comment signaler un obstacle ?

Utilisez le [formulaire de contact](/contact/) ou
[ouvrez un ticket](https://github.com/sebastienrousseau/corrallib.github.io/issues)
décrivant la page et le problème, et il sera corrigé.
