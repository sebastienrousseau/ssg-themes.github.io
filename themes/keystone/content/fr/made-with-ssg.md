---
name: "jspassgen"
short_name: "jspassgen"
title: "Conçu avec Static Site Generator | jspassgen"
description: "jspassgen.com est construit avec Static Site Generator (SSG) et le thème Prism, et déployé sur GitHub Pages par GitHub Actions."
keywords: "générateur de site statique, ssg rust, thème prism"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "made-with-ssg"
schema: "page"
changefreq: "monthly"
eyebrow: "Colophon"
headline: "Conçu avec Static Site Generator"
lead: "Comment ce site est construit et publié."
---
## Comment ce site est-il construit ?

jspassgen.com est généré par
[Static Site Generator](https://static-site-generator.com/) (SSG), un
générateur libre écrit en Rust, avec le thème Prism et une palette tirée du
logo de jspassgen. Chaque modification du dépôt du site est compilée par
GitHub Actions et déployée sur GitHub Pages ; rien de ce qui est compilé
n'est commité.

## Que vérifie la compilation ?

Chaque compilation vérifie le contraste des couleurs du thème, puis exécute
la barrière qualité et l'audit du générateur : données structurées, liens,
métadonnées, accessibilité, politique de sécurité du contenu et empreintes
Subresource Integrity. Un échec arrête le déploiement.
