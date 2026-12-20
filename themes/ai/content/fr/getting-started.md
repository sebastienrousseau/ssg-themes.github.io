---
title: "Premiers pas : installer la documentation"
description: "Téléchargez Sylvane, découvrez ses mises en page et préparez un site de documentation avec recherche et identité personnalisée."
keywords: "AI, thème documentation, installation, générateur de site statique"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "fr"
locale: "fr_FR"
name: "Sylvane"
category: "premiers pas"
alternate_en: "getting-started/"
alternate_fr: "fr/getting-started/"
translation_key: "getting-started"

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
jsonld_kind: "howto"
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

Sylvane est un thème de documentation avec des pages adaptatives, une recherche, une FAQ et des modes clair et sombre. Ce thème n’est pas une application d’assistant IA.

## Télécharger le thème

Téléchargez [l’archive ZIP de Sylvane](https://themes.static-site-generator.com/downloads/ai.zip) ou [l’archive tar.gz](https://themes.static-site-generator.com/downloads/ai.tar.gz). Le [code source du thème](https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/ai) est également disponible.

## Générer une copie locale

Il vous faut Python 3, `unzip` et ssg 0.0.77. Cette procédure a été vérifiée sous Linux avec l’archive ZIP et ssg 0.0.77. Dans un dossier de travail vide, placez le fichier `ai.zip`, puis lancez :

```sh
mkdir -p themes
unzip ai.zip -d themes
ssg build -f themes/ai/ssg.toml
cp -R themes/ai/assets/_root/. public/ai/
python3 -m http.server 8000 --directory public/ai
```

Ouvrez `http://localhost:8000/`. La page d’accueil est générée dans `public/ai/index.html`. La copie place le logo et les index de recherche là où le thème les attend. Arrêtez le serveur avec Ctrl+C.

Si `ssg` est introuvable, installez le générateur et vérifiez votre PATH. Si le logo ou la recherche manque, répétez la copie après la génération. Avant publication, remplacez le `base_url` d’exemple par votre domaine et vérifiez les URL canoniques.

## Découvrir les fichiers

Le dossier `_layouts/` contient les mises en page et les styles. Rédigez vos pages dans `content/` et adaptez la navigation et les libellés partagés dans `chrome/chrome.toml`. Le README du thème décrit les réglages.

## Personnaliser votre site

1. Remplacez l’identité Sylvane, la navigation et les pages de démonstration par les informations de votre produit.
2. Définissez l’adresse du site et vérifiez le titre et la description de chaque page.
3. Actualisez les index de recherche et de questions après chaque modification du contenu.
4. Générez le site et vérifiez les liens, la navigation et l’affichage sur plusieurs écrans.

Consultez la [configuration](/fr/configuration/) et la [FAQ](/fr/faq/) pour en savoir plus.
