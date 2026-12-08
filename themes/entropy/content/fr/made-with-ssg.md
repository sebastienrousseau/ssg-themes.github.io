---
name: "vrd"
short_name: "vrd"
title: "Fait avec Static Site Generator | vrd"
description: "vrdlib.com est construit avec Static Site Generator (SSG) et son propre thème, fondé sur Prism, puis déployé sur GitHub Pages par GitHub Actions."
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
headline: "Fait avec Static Site Generator"
lead: "Comment ce site est construit et publié."
---
## Comment ce site est-il construit ?

vrdlib.com est généré par
[Static Site Generator](https://static-site-generator.com/) (SSG), un
générateur libre écrit en Rust. Son thème, `vrdlib` dans la
[galerie de thèmes SSG](https://github.com/sebastienrousseau/ssg-themes.github.io),
est construit sur Prism, avec une palette tirée du logo de vrd. Chaque
modification du dépôt du site est construite par GitHub Actions et déployée
sur GitHub Pages ; rien de ce qui est construit n'est versionné.

## Que vérifie la construction ?

Chaque construction vérifie le contraste des couleurs du thème, puis exécute
le contrôle qualité et l'audit du générateur : données structurées, liens,
métadonnées, accessibilité, politique de sécurité du contenu et empreintes
Subresource Integrity. Un échec arrête le déploiement.
