---
name: "Belvedere"
author: "SSG Theme Suite"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-dashboard"
theme_colour: "#3b2fb8"
brand_mark: "B"
base_path: "/dashboard/"
date: "2026-10-14"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
brand_tagline: "Parc MCP · exemple"
footer_note: "Belvedere est une entreprise fictive. Noms, hôtes et chiffres de ces pages sont des données d’exemple."
locale_path: "/dashboard/fr/"
en_current: ""
fr_current: ' aria-current="true"'
label_skip: "Aller au contenu principal"
label_home: "Vue d’ensemble de Belvedere"
label_menu: "Menu"
label_nav: "Espace de travail"
label_langs: "Langue"
label_theme: "Changer le thème de couleur"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
label_search: "Rechercher dans l’espace"
search_placeholder: "Constats, serveurs…"
label_sample: "Données d’exemple"
label_account: "Compte"
account_name: "Opérateur d’exemple"
account_email: "operateur@example.com"
label_demo_content: "Données d’exemple partout."
label_footer_nav: "Pages de l’espace"
label_breadcrumb: "Fil d’Ariane"
slug_made_with: "fait-avec-static-site-generator"
foot_made_with: "Fait avec Static Site Generator"
crumb_root: "Belvedere · parc MCP"
nav_group_monitor: "Surveiller"
nav_group_configure: "Configurer"
nav_group_help: "Aide"
nav_overview: "Vue d’ensemble"
nav_findings: "Constats"
nav_findings_count: "7"
nav_findings_count_label: "7 ouverts"
nav_servers: "Serveurs"
nav_servers_count: "5"
nav_servers_count_label: "5 serveurs"
nav_settings: "Paramètres"
nav_about: "À propos du thème"
nav_contact: "Signaler un problème"
slug_findings: "constats"
slug_servers: "serveurs"
slug_settings: "parametres"
slug_about: "a-propos"
slug_contact: "contact"
snapshot_title: "Instantané hors ligne"
snapshot_time: "14 oct. 2026, 09:00 UTC"
snapshot_note: "Une capture en lecture seule. Rien n’est en direct sur ces pages."
label_shortcuts: "Raccourcis clavier"
keys_title: "Raccourcis clavier"
keys_close: "Fermer"
keys_search: "Ouvrir la recherche"
keys_focus: "Rechercher depuis n’importe où"
keys_go: "Aller à Vue d’ensemble, Constats, Serveurs ou Paramètres"
keys_rows: "Passer d’une ligne de tableau à l’autre"
keys_open: "Ouvrir la ligne active"
keys_escape: "Fermer un volet ou une boîte de dialogue"
keys_help: "Afficher cette liste"
keys_toggle: "Raccourcis à une touche"
keys_toggle_hint: "Désactivez-les s’ils gênent votre lecteur d’écran ou la saisie vocale."
drawer_close: "Fermer le détail"
title: "Fait avec Static Site Generator | Belvedere"
description: "Comment est construit le tableau de bord d’exemple Belvedere : SSG écrit ses graphiques, tableaux et volets en HTML, et Skeletonic les met en forme."
keywords: "générateur de site statique, skeletonic, tableau de bord statique"
layout: "page"
translation_key: "made-with-ssg"
crumb: "Fait avec Static Site Generator"
headline: "Comment ce tableau de bord est construit"
lead: "Un tableau de bord sans serveur : chaque page a été écrite sur disque une fois, avant que vous ne l’ouvriez."
---
## Construit par Static Site Generator

[Static Site Generator](https://static-site-generator.com/) transforme les fichiers Markdown et les en-têtes de ce thème en pages. Les indicateurs, l’anneau d’état, les graphiques et chaque tableau sont du HTML et du SVG en ligne dans les fichiers produits : la vue d’ensemble s’affiche sans base de données, sans appel d’API et sans framework côté navigateur. Le code source est [sur GitHub](https://github.com/sebastienrousseau/static-site-generator).

Le générateur écrit aussi l’index de recherche de la barre supérieure, l’édition française à côté de l’anglaise, les plans du site et le JSON-LD de chaque page.

## Mis en forme avec Skeletonic

[Skeletonic](https://skeletonic.com/) est le socle CSS sous la feuille de style du thème. Il remet à zéro les styles du navigateur et fournit les jetons que ce tableau de bord redéfinit pour ses palettes claire et sombre, sa grille de 20 px et ses couleurs de sévérité.

## Ce que cela change pour cette démonstration

- Ni cookies, ni mesure d’audience, ni requêtes tierces : une politique de sécurité limitée à la même origine les bloque.
- Le tri, le filtrage, le volet et les raccourcis tiennent dans un petit script ; sans lui, les tableaux et les fiches de constats restent lisibles dans l’ordre.
- Les jetons de couleur et les pages rendues sont vérifiés au niveau WCAG AAA par les contrôles de la galerie à chaque commit.

Parcourez les autres thèmes dans la [galerie de thèmes SSG](https://themes.static-site-generator.com/).
