---
name: "Apex"
short_name: "AX"
title: "Comment Apex est construit | Thème portfolio Apex"
description: "Comment Apex est construit : héritage de gabarits et partiels, jetons de couleur en couches, critères WCAG visés et navigateurs pris en charge."
keywords: "architecture du thème apex, héritage de gabarits, jetons de design, wcag 2.2"
author: "SSG Theme Suite"
date: "2026-08-11"
layout: "about"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
label_nav: "Principale"
label_menu: "Menu"
label_theme: "Thème sombre"
nav_label_home: "Accueil"
nav_label_projects: "Études de cas"
nav_label_frameworks: "Référentiels"
nav_label_about: "À propos"
nav_label_contact: "Contact"
slug_projects: "etudes-de-cas"
slug_frameworks: "referentiels"
slug_about: "a-propos"
slug_contact: "contact"
schema: "page"
changefreq: "monthly"
copyright_year: "2026"
form_origin: "https://example.com"
news_publication_date: "2026-08-11"
nav_about: "true"
eyebrow: "À propos"
headline: "Comment Apex est assemblé"
lead: "Un aperçu des gabarits, des jetons, des objectifs d'accessibilité et des compromis qui les accompagnent."
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
ui_case_studies: "Études de cas"
ui_frameworks: "Référentiels"
ui_specifications: "Spécifications"
ui_json_feed: "Flux JSON"
ui_built_with: "Construit avec"
ui_static_site_generator: "Static Site Generator"
ui_built_with_2: "Construit avec"
ui_made_with_ssg: "Réalisé avec SSG"
ui_wcag_2_2_aa: ". Conformité WCAG 2.2 AA vérifiée en intégration continue."
ui_language: "Langue"
locale_path: "/apex/fr/"
base_path: "/apex/"
en_current: ""
fr_current: ' aria-current="true"'
translation_key: "about"
ui_footer_work: "Travaux"
ui_footer_theme: "Thème"
ui_footer_feeds: "Flux"
ui_footer_sitemap: "Plan du site"
ui_footer_licence: "Publié sous licence MIT."
label_skip: "Aller au contenu principal"
---

## Architecture des gabarits

Chaque mise en page du dossier `_layouts/` hérite d'une seule coquille de
document :

- `base.html` contient le `<head>`, le lien d'évitement et un bloc `main`.
- Chaque mise en page commence par `{{#extends "base"}}` et remplit ce bloc.
- `header.html` et `footer.html` sont des partiels, inclus avec
  `{{> header}}` et `{{> footer}}`.

Le texte de chaque page est le corps Markdown du fichier correspondant
dans `content/`, injecté avec `{{!content}}`. Le `!` désigne la forme non
échappée ; un simple `{{content}}` afficherait le HTML produit sous forme
de texte visible.

## Jetons de design

Couleurs, échelle typographique et espacements sont des propriétés
personnalisées regroupées dans `@layer tokens`. La feuille de style déclare
une fois l'ordre de ses couches (reset, tokens, base, layout, components,
utilities) : un site peut donc surcharger n'importe quel composant depuis
sa propre feuille sans recourir à `!important`.

Le mode sombre est écrit trois fois, à dessein : sur `:root` pour le thème
clair par défaut, dans `prefers-color-scheme: dark` protégé par
`:root:not([data-theme="light"])`, et sur `:root[data-theme="dark"]`. Ces
trois règles couvrent les trois situations possibles : clair choisi,
sombre choisi, ou réglage du système.

## Accessibilité

| Critère | Niveau | Mise en œuvre |
| --- | --- | --- |
| 1.4.3 / 1.4.6 Contraste | AA / AAA | Paires de jetons vérifiées à 7:1 pour le texte |
| 1.4.10 Redistribution | AA | Grilles adaptatives, aucun défilement horizontal à 320 px |
| 1.4.11 Contraste non textuel | AA | Bordures et anneau de focus vérifiés à 3:1 |
| 2.1.1 Clavier | A | Chaque commande est un vrai bouton ou un vrai lien |
| 2.4.5 Accès multiples | AA | Navigation, liens de pied de page, recherche et plan du site |
| 2.4.7 / 2.4.13 Focus | AA / AAA | Contour `:focus-visible` de 3 px, décalé |
| 2.3.3 Animations | AAA | Bloc global `prefers-reduced-motion` |
| 2.5.8 Taille des cibles | AA | Boutons et liens d'au moins 44 px de haut |

## Navigateurs pris en charge

Apex s'appuie sur les couches de cascade, les requêtes de conteneur et
`:focus-visible` ; il vise donc Chrome 111+, Firefox 128+ et Safari 16.4+.
Les navigateurs plus anciens affichent un document lisible en flux normal,
car rien dans la page ne dépend d'un positionnement absolu.
