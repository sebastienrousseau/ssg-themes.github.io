---
name: "kyberlib"
short_name: "kyberlib"
title: "Réalisé avec Static Site Generator | kyberlib"
description: "kyberlib.com est construit avec Static Site Generator (SSG) et son thème kyberlib, dérivé de Prism, puis déployé sur GitHub Pages par GitHub Actions."
keywords: "static site generator, ssg rust, thème prism"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "made-with-ssg"
schema: "page"
changefreq: "monthly"
eyebrow: "Colophon"
headline: "Réalisé avec Static Site Generator"
lead: "Comment ce site est construit et publié."
---
## Comment ce site est-il construit ?

kyberlib.com est généré par
[Static Site Generator](https://static-site-generator.com/) (SSG), un
générateur libre écrit en Rust, avec le thème kyberlib de la
[galerie de thèmes SSG](https://themes.static-site-generator.com/kyberlib/),
dérivé de Prism, dont la palette reprend le logo de kyberlib. Chaque
modification du dépôt du site est construite par GitHub Actions et déployée
sur GitHub Pages ; aucun fichier généré n'est versionné.

## Que vérifie la construction ?

Chaque construction vérifie le contraste des couleurs du thème, puis exécute
le contrôle qualité et l'audit du générateur : données structurées, liens,
métadonnées, accessibilité, politique de sécurité du contenu et empreintes
Subresource Integrity. Un échec bloque le déploiement.
