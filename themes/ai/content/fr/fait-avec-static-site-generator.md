---
title: "Fait avec Static Site Generator | Sylvane"
description: "Comment la documentation d’exemple Sylvane est construite : Static Site Generator produit ses guides et son index de recherche, Skeletonic son style de base."
keywords: "Sylvane, générateur de site statique, Skeletonic, construction de la documentation"
author: "SSG Theme Suite"
date: "2026-12-20"
layout: "page"
language: "fr"
locale: "fr_FR"
name: "Sylvane"
category: "à propos"
alternate_en: "made-with-static-site-generator/"
alternate_fr: "fr/fait-avec-static-site-generator/"
translation_key: "made-with-static-site-generator"

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
brand_mark: "A"
brand_logo: "/sylvane-mark.svg"
brand_strong: "Sylvane"
brand_rest: ""
title_suffix: " · Sylvane"
theme_color: "#343bb4"
fonts_css: ""
img_origin: ""
media_origin: ""
favicon_ico: "/favicon.ico"
favicon_svg: ""
apple_touch_icon: ""
og_image: ""
org_name: "SSG Theme Suite"
org_url: "https://themes.static-site-generator.com/"
search_index: "/search.json"
qa_index: "/qa.json"
sw_url: ""
jsonld_kind: ""
top_1_label: "Source"
top_1_url: "https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/ai"
ver_current: "v0.0.1"
copyright: "Released under the MIT licence."
sidebar: "<details> <summary>Premiers pas</summary> <ul><li><a href=\"/fr/\">Présentation</a></li><li><a href=\"/fr/getting-started/\">Premiers pas</a></li></ul> </details> <details> <summary>Référence</summary> <ul><li><a href=\"/fr/configuration/\">Configuration</a></li></ul> </details> <details> <summary>Aide</summary> <ul><li><a href=\"/fr/faq/\">Questions fréquentes</a></li></ul> </details>"
home_url: "/fr/"
lang_code: "FR"
lang_links: "<li><a href=\"/\" hreflang=\"en-GB\" lang=\"en-GB\">English (GB)</a></li><li><a href=\"/fr/\" hreflang=\"fr\" lang=\"fr\" aria-current=\"true\">Français</a></li>"
top_2_label: "FAQ"
top_2_url: "/fr/faq/"
ver_links: "<li><a href=\"/\" aria-current=\"true\">v0.0.1</a></li>"
foot_1_label: "Aide"
foot_1_url: "/fr/faq/"
foot_2_label: "Interroger la documentation"
foot_2_url: "/fr/?open=ask"
footer_note: "Une documentation pour des réponses claires"
t_skip: "Aller au contenu"
t_menu: "Sections"
t_search: "Rechercher"
t_links: "Liens du projet"
t_version: "Version de la documentation"
t_language: "Langue"
t_mode: "Thème de couleur :"
t_mode_system: "Système"
t_mode_light: "Clair"
t_mode_dark: "Sombre"
t_sections: "Sections de la documentation"
t_breadcrumb: "Fil d’Ariane"
t_home: "Docs"
t_toc: "Sur cette page"
t_pagination: "Navigation entre les pages"
t_prev: "Précédent"
t_next: "Suivant"
t_dialog: "Rechercher et demander"
t_tab_search: "Rechercher"
t_tab_ask: "Interroger la documentation"
t_close: "Fermer"
t_search_query: "Recherche"
t_search_placeholder: "Rechercher dans toutes les pages…"
t_search_hint: "Saisissez votre recherche. Les résultats sont classés hors ligne, dans votre navigateur."
t_no_match: "Aucun résultat. Essayez une autre formulation."
t_ask_label: "Posez une question sur la documentation"
t_ask_placeholder: "Par exemple : comment actualiser l’index de recherche ?"
t_ask_button: "Demander"
t_assistant_fallback: "L’assistant est indisponible. Voici les résultats de la documentation."
t_answer_direct: "Réponse directe"
t_answer_sources: "Sources de réponse"
t_answer_sources_lead: "Pas de réponse exacte. Ces pages devraient vous aider :"
t_answer_none: "Aucune page pertinente"
t_answer_none_lead: "Essayez de reformuler la question."
t_source: "Source"
t_match: "correspondance"
t_copy: "Copier"
t_copy_label: "Copier le code"
t_copied: "Copié"
t_copied_status: "Code copié dans le presse-papiers"
t_install: "Installer l’application de documentation"
t_built_with: "Construit avec"
slug_made_with: "fr/fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
# End of theme chrome.
---
## Des réponses livrées sous forme de fichiers

Les guides de Sylvane, des premiers pas à la référence de configuration
en passant par la FAQ, sont rédigés en Markdown. [Static Site
Generator](https://static-site-generator.com/) les compile avec les
gabarits du thème Assistant en HTML statique, en anglais comme en
français, et un script fourni avec le thème écrit l’index JSON
qu’interroge le champ de recherche. La recherche se fait donc dans
votre navigateur, sur des fichiers publiés avec les pages ; seul le
service d’assistant facultatif, lorsqu’un site en déclare un, envoie
une question ailleurs.

Le code du générateur est ouvert à tous dans le [dépôt Static Site
Generator sur GitHub](https://github.com/sebastienrousseau/static-site-generator).

## Une base commune pour la mise en page

[Skeletonic](https://skeletonic.com/) est la feuille de style de
fond : son échelle typographique, ses espacements et ses jetons de
couleur donnent leur rythme à chaque page. Le thème habille par-dessus
la barre latérale, la fenêtre de recherche et les blocs de code.

## Contenu d’exemple

Sylvane est un nom de produit fictif qui sert à présenter le thème
Assistant. La [galerie des thèmes SSG](https://themes.static-site-generator.com/)
réunit les autres thèmes construits de la même manière.
