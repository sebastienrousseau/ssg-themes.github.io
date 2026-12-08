---
name: "audioanalyser"
short_name: "audioanalyser"
title: "Construit avec Static Site Generator | Audio Analyser"
description: "Le site d'Audio Analyser est construit avec Static Site Generator (SSG) et le thème Prism, et déployé sur GitHub Pages par GitHub Actions."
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
headline: "Construit avec Static Site Generator"
lead: "Comment ce site est construit et publié."
---
## Comment ce site est-il construit ?

Ce site est généré par
[Static Site Generator](https://static-site-generator.com/) (SSG), un
générateur libre écrit en Rust, avec le thème Prism et une palette tirée du
logo d'Audio Analyser. Chaque modification du dépôt est construite par
GitHub Actions et déployée sur GitHub Pages ; rien de construit n'est
versionné.

## Que vérifie la construction ?

Chaque construction vérifie le contraste des couleurs du thème, puis lance
la barrière de qualité et l'audit du générateur : données structurées,
liens, métadonnées, accessibilité, politique de sécurité du contenu et
empreintes Subresource Integrity. Un échec arrête le déploiement.
