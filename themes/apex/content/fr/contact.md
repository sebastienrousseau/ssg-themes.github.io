---
name: "Apex"
short_name: "AX"
title: "Envoyer une demande | Thème portfolio Apex"
description: "La page de demande d'Apex : un formulaire de trois champs pour décrire une mission, envoyé vers l'adresse que vous fixez dans l'en-tête de la page."
keywords: "formulaire de contact apex, demande de mission de conseil"
author: "SSG Theme Suite"
date: "2026-08-11"
layout: "contact"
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
changefreq: "yearly"
copyright_year: "2026"
form_origin: "https://example.com"
news_publication_date: "2026-08-11"
nav_contact: "true"
eyebrow: "Contact"
headline: "Proposer une mission"
lead: "Sur un site achevé, c'est ici qu'un futur client vous écrit : un nom, une adresse et quelques lignes sur la mission envisagée."
form_action: "https://example.com/your-form-endpoint"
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
translation_key: "contact"
ui_footer_work: "Travaux"
ui_footer_theme: "Thème"
ui_footer_feeds: "Flux"
ui_footer_sitemap: "Plan du site"
ui_footer_licence: "Publié sous licence MIT."
cf_label_name: "Votre nom"
cf_label_email: "Adresse électronique"
cf_hint_email: "Utilisée uniquement pour répondre à cette demande."
cf_label_message: "La mission en quelques lignes"
cf_submit: "Envoyer la demande"
label_skip: "Aller au contenu principal"
---

Dans cette démonstration, le formulaire est envoyé vers une adresse
fictive sur `example.com` : rien de ce que vous saisissez ne parvient à
quiconque. Sur votre propre site, renseignez `form_action` dans l'en-tête
de cette page et `form_origin` sur chaque page avec l'adresse de votre
service de formulaires. Tout point d'arrivée acceptant une requête `POST`
standard convient.

Le formulaire ne demande aucun JavaScript : c'est un formulaire HTML
classique aux champs étiquetés, que le navigateur envoie comme n'importe
quel autre. Le thème ne conserve rien et n'exécute aucun script tiers sur
cette page.
