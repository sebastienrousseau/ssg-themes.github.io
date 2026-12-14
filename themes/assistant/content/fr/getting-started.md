---
title: "Documentation d’assistant IA : premiers pas"
description: "Découvrez un exemple de configuration, du choix d’un modèle à la connexion d’une messagerie et à la première conversation."
keywords: "installation, premiers pas, première conversation, messagerie, fournisseur"
author: "Your Organisation"
date: "2026-12-08"
layout: "page"
language: "fr"
locale: "fr_FR"
name: "Avela"
category: "premiers pas"
translation_key: "getting-started"

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
brand_mark: "A"
brand_logo: "/avela-mark.svg"
brand_strong: "Avela"
brand_rest: ""
title_suffix: " · Avela"
theme_color: "#343bb4"
fonts_css: ""
img_origin: ""
media_origin: ""
favicon_ico: "/favicon.ico"
favicon_svg: ""
apple_touch_icon: ""
og_image: ""
org_name: "Your Organisation"
org_url: "https://example.com/"
search_index: "/search.json"
qa_index: "/qa.json"
sw_url: ""
jsonld_kind: "howto"
top_1_label: "Source"
top_1_url: "https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/assistant"
ver_current: "1.0"
copyright: "© 2026 Your Organisation. Released under the MIT licence."
sidebar: "<details> <summary>Getting started</summary> <ul><li><a href=\"/\">Overview</a></li><li><a href=\"/getting-started/\">Getting started</a></li></ul> </details> <details> <summary>Reference</summary> <ul><li><a href=\"/configuration/\">Configuration</a></li></ul> </details> <details> <summary>Help</summary> <ul><li><a href=\"/faq/\">Questions and answers</a></li></ul> </details>"
home_url: "/fr/"
lang_code: "FR"
lang_links: "<li><a href=\"/\" hreflang=\"en-GB\" lang=\"en-GB\">English (GB)</a></li><li><a href=\"/fr/\" hreflang=\"fr\" lang=\"fr\" aria-current=\"true\">Français</a></li>"
top_2_label: "FAQ"
top_2_url: "/faq/"
ver_links: "<li><a href=\"/\" aria-current=\"true\">1.0 (latest)</a></li><li><a href=\"https://example.com/releases\">Toutes les versions</a></li>"
foot_1_label: "Aide"
foot_1_url: "/faq/"
foot_2_label: "Interroger la documentation"
foot_2_url: "/fr/?open=ask"
footer_note: "Un thème de documentation avec du contenu d’exemple"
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
t_ask_placeholder: "Par exemple : comment connecter une application de messagerie ?"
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
# End of theme chrome.
---

Ce guide illustre la documentation d’un assistant fictif. Avela fournit le thème de documentation, pas l’application d’assistant. Remplacez les commandes, fournisseurs et intégrations d’exemple par des étapes vérifiées pour votre produit.

## Avant de publier

1. Remplacez l’adresse de téléchargement fictive et testez l’installation.
2. Présentez les fournisseurs, prérequis et intégrations réellement pris en charge.
3. Actualisez la navigation, l’index de recherche et la FAQ.
4. Testez une première conversation et expliquez les choix de confidentialité et d’approbation.

Consultez le [code source et les notes du thème](https://github.com/sebastienrousseau/ssg-themes.github.io/tree/main/themes/assistant) pour le personnaliser.

## Exemple d’installation

Cette commande utilise une adresse fictive. Remplacez-la par l’adresse de publication de votre produit.

Adaptez les étapes suivantes à votre produit avant de publier votre documentation.

```sh
curl -LO https://example.com/releases/assistant-1.0.0.tar.gz
tar -xzf assistant-1.0.0.tar.gz
./assistant --version
```

## Choisir un fournisseur

Indiquez le fournisseur de modèles dans `config.yaml`. L’assistant le lit au démarrage.

## Tenir une première conversation

Lancez l’assistant dans le terminal et posez-lui une question.

```sh
./assistant chat
```

<div class="admonition" data-type="note"><span class="admonition-title">Remarque</span><p>Cet exemple décrit une étape d’approbation. Vérifiez le fonctionnement de votre propre produit.</p></div>
