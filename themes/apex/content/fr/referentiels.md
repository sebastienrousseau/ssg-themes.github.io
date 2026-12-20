---
name: "Apex"
short_name: "AX"
title: "Conventions du portfolio | Thème portfolio Apex"
description: "Les conventions éditoriales qu'Apex applique à un portfolio de conseil : l'objet d'abord, des chiffres sourcés, une navigation unique et des formulaires utiles."
keywords: "structure de portfolio, conventions éditoriales, thème apex"
author: "SSG Theme Suite"
date: "2026-08-11"
layout: "frameworks"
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
nav_frameworks: "true"
eyebrow: "Référentiels"
headline: "Des conventions qui méritent d'être gardées"
lead: "Apex applique un petit nombre de partis pris. Chacun est là parce que le retirer a un coût réel."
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
translation_key: "frameworks"
ui_footer_work: "Travaux"
ui_footer_theme: "Thème"
ui_footer_feeds: "Flux"
ui_footer_sitemap: "Plan du site"
ui_footer_licence: "Publié sous licence MIT."
label_skip: "Aller au contenu principal"
---

## Une idée par page, énoncée d'emblée

Chaque mise en page commence par un surtitre, un titre et un chapeau, tirés
de l'en-tête de la page plutôt qu'écrits dans le HTML. Les utilisateurs de
lecteurs d'écran connaissent ainsi l'objet de la page dès les trois
premiers éléments qui suivent le repère principal, et les moteurs de
recherche reçoivent une description fidèle à son contenu.

## Un chiffre a besoin d'une source

Chaque carte de la page d'accueil porte, sous son chiffre, une phrase qui
en indique l'origine. Un client de haut niveau lit un chiffre sans source
comme un ornement ; avec une source, il le lit comme une preuve.

## La navigation tient dans un seul fichier

`header.html` est un partiel inclus par chaque mise en page. Il n'existe
aucune seconde copie susceptible de diverger, et la page courante reçoit
`aria-current="page"` grâce à un indicateur de l'en-tête, tel que
`nav_projects`.

## Un formulaire doit avoir une destination

`contact.html` lit son point d'arrivée dans le champ `form_action`. Le
moteur de gabarits traite une balise non résolue comme une erreur de
construction : une page de contact sans destination fait donc échouer la
construction, au lieu de publier un formulaire qui perdrait ce que les
visiteurs saisissent.

## Le contenu reste du contenu

Le texte des pages est écrit en Markdown, pas en HTML. Vous pouvez
réorganiser la prose de n'importe quelle page sans ouvrir de mise en page,
et un traducteur peut travailler sur le seul Markdown.
