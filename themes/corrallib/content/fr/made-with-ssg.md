---
name: "Corral"
short_name: "Corral"
title: "Réalisé avec Static Site Generator | Corral"
description: "corrallib.com est construit avec Static Site Generator (SSG) et le thème Prism, et déployé sur GitHub Pages par GitHub Actions."
keywords: "générateur de site statique, ssg rust, thème prism"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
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

corrallib.com est généré par [Static Site Generator](https://static-site-generator.com/)
(SSG), un générateur libre écrit en Rust, avec le thème Prism. Chaque
modification du dépôt du site est construite par GitHub Actions et déployée
sur GitHub Pages ; aucun fichier généré n'est committé.

## Que vérifie la construction ?

Le contrôle qualité et l'audit du générateur s'exécutent à chaque
construction : données structurées, liens, métadonnées, accessibilité,
politique de sécurité du contenu et empreintes Subresource Integrity. Un
échec bloque le déploiement.
