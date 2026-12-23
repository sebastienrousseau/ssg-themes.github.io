---
name: "Research"
short_name: "AT"
title: "Articles de démonstration sur les pôles de savoir | Research"
description: "Des essais de démonstration sur la structure d’un pôle de connaissances, l’écriture pour la citation et la mise à jour des pages."
keywords: "research articles, index d'articles, démonstration de thème éditorial"
author: "SSG Theme Suite"
date: "2026-08-11"
news_publication_date: "2026-08-11"
layout: "articles"
language: "fr"
lang_code: "FR"
lang_change: "Changer de langue"
base_path: "/research/"
en_current: ''
fr_current: ' aria-current="true"'
schema: "page"
tags: ["method", "editorial"]
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://example.com"
nav_articles: "true"
eyebrow: "Articles"
headline: "Écrits"
lead: "Des entrées de démonstration illustrant la forme de l'index. Remplacez-les par les vôtres."
translation_key: "articles"
slug_articles: "articles/"
slug_papers: "publications/"
slug_about: "a-propos/"
slug_contact: "nous-contacter/"
label_skip: "Aller au contenu principal"
label_home: "Accueil"
label_langs: "Langue"
label_articles: "Articles"
label_papers: "Publications"
label_about: "À propos"
label_contact: "Nous contacter"
footer_writing: "Écrits"
footer_hub: "Le site"
footer_feeds: "Flux"
footer_built: "Réalisé avec"
footer_sitemap: "Plan du site"
footer_licence: "Publié sous licence MIT."
footer_colophon: "Réalisé avec Static Site Generator (SSG). Conformité WCAG 2.2 AA vérifiée en intégration continue."
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

## Structurer un pôle de connaissances

La plupart des pôles commencent comme des blogues et le restent, ce qui
explique pourquoi tant d'entre eux deviennent inutilisables passé la deuxième
année. Un flux suit l'ordre d'écriture. Un pôle suit
l'ordre dont le lecteur a besoin. Ces deux ordres divergent vite.

Le remède consiste à séparer tôt les pages durables des pages datées.
Donnez aux premières des adresses stables, et laissez les secondes y
renvoyer.

## Écrire pour être cité

Une page que l'on cite est une page que l'on peut citer avec précision. Il lui faut
des intertitres stables et une date visible, doublée d'un élément `<time>`
lisible par machine. Quand un point important change, ajoutez une note de
correction plutôt qu'une retouche discrète.

Le gabarit `article` du thème Research produit les deux formes de date. Il
garde aussi, au-dessus du texte, la place d'un chapeau qui énonce la thèse.

## Mettre à jour plutôt que réécrire

Une mise à jour ajoute ; une réécriture remplace. Pensez au lecteur qui a mis
la page en favori il y a deux ans. Si ce qu'il trouve aujourd'hui le
dérouterait, c'était une réécriture. Elle mérite une nouvelle adresse et un
renvoi depuis l'ancienne.

## Ajouter les vôtres

Créez un fichier Markdown dans `content/` avec `layout: "article"` et les
champs d'en-tête listés dans `content.schema.toml`. La compilation valide ces
champs : une date mal saisie fait échouer la construction plutôt que la page.
Vous pouvez aussi parcourir les entrées par mot-clé dans [l'index des tags](../tags/).
