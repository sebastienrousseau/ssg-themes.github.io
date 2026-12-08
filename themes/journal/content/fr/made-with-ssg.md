---
name: "rlg"
short_name: "rlg"
title: "Construit avec Static Site Generator | rlg"
description: "rustlogs.com est construit avec Static Site Generator (SSG) et son propre thème, fondé sur Prism, puis déployé sur GitHub Pages."
keywords: "static site generator, ssg rust, thèmes ssg, thème prism"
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

rustlogs.com est généré par
[Static Site Generator](https://static-site-generator.com/) (SSG), un
générateur libre écrit en Rust. Son thème, `rustlogs` dans la
[galerie de thèmes SSG](https://github.com/sebastienrousseau/ssg-themes.github.io),
est construit sur Prism, avec une palette tirée du logo de rlg. Chaque
modification du dépôt du site est construite par GitHub Actions et déployée
sur GitHub Pages ; rien de ce qui est généré n'est versionné.

## Que vérifie le build ?

Chaque build vérifie le contraste des couleurs du thème, puis exécute la
barrière qualité et l'audit du générateur : données structurées, liens,
métadonnées, accessibilité, politique de sécurité du contenu et empreintes
Subresource Integrity. Un échec bloque le déploiement.
