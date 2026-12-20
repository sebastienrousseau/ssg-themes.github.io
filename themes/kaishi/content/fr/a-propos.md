---
name: "Kaishi"
short_name: "KA"
title: "Comment Kaishi est construit | thème Kaishi"
description: "La structure du thème de départ Kaishi, les deux fichiers à modifier, la vérification d'un changement de couleur et les navigateurs visés."
keywords: "kaishi about, theme architecture, customisation"
author: "SSG Theme Suite"
date: "2026-08-11"
news_publication_date: "2026-08-11"
layout: "about"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
schema: "page"
changefreq: "monthly"
copyright_year: "2026"
form_origin: "https://example.com"
nav_about: "true"
eyebrow: "À propos"
headline: "Comment Kaishi est construit"
lead: "L'architecture en bref, et les deux fichiers que vous modifierez réellement."
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
ui_features: "Fonctionnalités"
ui_primary: "Principale"
ui_features_2: "Fonctionnalités"
ui_json_feed: "JSON Feed"
ui_built_with: "Construit avec"
ui_static_site_generator: "Static Site Generator"
ui_built_with_2: "Construit avec"
ui_made_with_ssg: "Réalisé avec SSG"
ui_wcag_2_2_aa: ". Conformité WCAG 2.2 AA vérifiée en intégration continue."
ui_language: "Langue"
locale_path: "/kaishi/fr/"
base_path: "/kaishi/"
en_current: ""
fr_current: ' aria-current="true"'
ui_skip: "Aller au contenu principal"
ui_menu: "Menu"
ui_about: "À propos"
ui_contact: "Contact"
ui_product: "Produit"
ui_company: "Le projet"
ui_feeds: "Flux"
ui_sitemap: "Plan du site"
ui_licence: "Publié sous licence MIT."
translation_key: "about"
slug_about: "a-propos"
slug_contact: "contact"
slug_features: "fonctionnalites"
---

## Structure

```
themes/kaishi/
├── ssg.toml            nom du site, description, URL de base
├── content/            textes des pages en Markdown, le français dans content/fr/
└── _layouts/
    ├── base.html       coque du document, déclare le bloc `main`
    ├── header.html     partiel de navigation
    ├── footer.html     partiel de pied de page
    ├── index.html      page d'accueil ; les gabarits about, features,
    │                   contact, page et 404 étendent base de la même façon
    └── styles.css      tout le système de design
```

## Les deux fichiers que vous modifierez

`ssg.toml` porte le nom du site, sa description et son URL de base. C'est en
le négligeant qu'un site finit par publier un `llms.txt` qui annonce
« MySsgSite » et un JSON-LD qui pointe vers `127.0.0.1`.

`_layouts/styles.css` déclare d'abord ses couches de cascade, puis un bloc
`@layer tokens` qui contient chaque couleur, chaque pas typographique et
chaque espacement. Modifiez `--accent` à cet endroit et tout le thème suit.

## Vérifier une modification

Lancez `make check` depuis la racine du dépôt. La commande lit les blocs de
jetons et vérifie chaque paire déclarée par rapport à sa cible WCAG, 7:1 pour
le texte et 3:1 pour les bordures et l'anneau de focus, en mode clair comme
en mode sombre. Un jeton qui échoue fait échouer la construction : ce n'est
pas un simple avertissement.

## Navigateurs visés

Couches de cascade, requêtes de conteneur et `:focus-visible` : Chrome 111+,
Firefox 128+, Safari 16.4+. Les navigateurs plus anciens reçoivent un contenu
lisible sans mise en forme plutôt qu'une mise en page cassée.
