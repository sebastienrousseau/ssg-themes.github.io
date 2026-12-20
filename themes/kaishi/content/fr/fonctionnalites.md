---
name: "Kaishi"
short_name: "KA"
title: "Fonctionnalités et absences | thème Kaishi"
description: "Tout ce que contient le thème de départ Kaishi, ce qui vient du générateur plutôt que du thème, et ce qu'il laisse délibérément de côté."
keywords: "kaishi features, ssg theme features"
author: "SSG Theme Suite"
date: "2026-08-11"
news_publication_date: "2026-08-11"
layout: "features"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
schema: "page"
changefreq: "monthly"
copyright_year: "2026"
form_origin: "https://example.com"
nav_features: "true"
eyebrow: "Fonctionnalités"
headline: "Ce qu'il y a dans la boîte"
lead: "Une liste courte, décrite honnêtement. Quand une capacité vient du générateur plutôt que du thème, c'est précisé."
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
translation_key: "features"
slug_about: "a-propos"
slug_contact: "contact"
slug_features: "fonctionnalites"
---

## Ce que fournit le thème

- Six gabarits de page qui partagent un même `base.html` par héritage
- En-tête, pied de page et navigation en partiels : un fichier à modifier, pas six
- Un système de couleurs à base de jetons, avec palettes claire et sombre, toutes deux vérifiées
- Un menu dépliant qui fonctionne au clavier comme à la souris
- Un formulaire de contact envoyé à l'adresse que vous configurez
- Des anneaux `:focus-visible` et un bloc global `prefers-reduced-motion`

## Ce que fournit le générateur

Ces éléments viennent de Static Site Generator, pas du thème. Le rôle du
thème est de les relier et de les habiller.

- Une recherche côté client, injectée sous forme de boîte de dialogue accessible, avec SRI sur son script
- Des flux RSS, Atom et JSON Feed, générés depuis le même contenu
- `sitemap.xml`, `robots.txt` et un manifeste d'application web
- Une nomenclature logicielle CycloneDX de la construction
- Un `llms.txt` pour la découverte par les agents, rempli depuis `ssg.toml`
- Des empreintes CSS et JS avec des hachages Subresource Integrity

## Délibérément absent

- Aucune police web. La pile typographique utilise les polices déjà présentes
  sur l'appareil : rien ne se recompose tardivement et aucun tiers ne voit
  l'adresse IP de vos visiteurs.
- Aucune police d'icônes ni bibliothèque d'icônes. Les quelques icônes sont en SVG intégré.
- Pas de carrousel, pas de système de fenêtres modales, pas de bibliothèque d'animation.
- Pas de mesure d'audience. Ajoutez la vôtre si besoin, et déclarez-la.
