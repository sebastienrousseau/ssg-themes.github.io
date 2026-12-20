---
title: "Configurer navigation, recherche et assistant"
description: "Configurez la navigation, les métadonnées, la recherche locale et un service d’assistant facultatif pour votre site Sylvane."
keywords: "configuration Sylvane, recherche documentaire, métadonnées, service assistant"
author: "SSG Theme Suite"
date: "2026-12-08"
layout: "page"
language: "fr"
locale: "fr_FR"
name: "Sylvane"
category: "référence"
alternate_en: "configuration/"
alternate_fr: "fr/configuration/"
translation_key: "configuration"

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

Sylvane utilise les métadonnées de chaque page pour l’identité, la navigation et les libellés. Le fichier `chrome/chrome.toml` permet de conserver des valeurs communes.

## Modifier la navigation

Modifiez `chrome/chrome.toml` et `chrome/sidebar.html`. Depuis le dossier de travail décrit dans les [premiers pas](/fr/getting-started/), appliquez les valeurs partagées :

```sh
python3 themes/ai/scripts/sync-chrome.py --config themes/ai/chrome/chrome.toml --content themes/ai/content
```

## Définir les métadonnées

Donnez à chaque page un titre descriptif et une description fidèle. Avant publication, définissez l’adresse de votre site dans la configuration du générateur et vérifiez les URL canoniques, les images sociales et le nom de l’auteur.

## Actualiser la recherche

Après toute modification du contenu, reconstruisez les index, générez le site et copiez les ressources :

```sh
python3 themes/ai/scripts/build-search.py
ssg build -f themes/ai/ssg.toml
cp -R themes/ai/assets/_root/. public/ai/
```

## Connecter un service d’assistant

La recherche fonctionne sans modèle. Pour générer des réponses, configurez `assistant_endpoint` avec une URL de même origine. Votre serveur reçoit un objet JSON comme `{"question":"Comment installer le thème ?"}` et renvoie une réponse comme `{"answer":"Consultez les premiers pas."}`. En cas d’échec, Sylvane affiche les résultats de la recherche locale.

Conservez les clés API sur le serveur et expliquez le traitement des questions dans votre politique de confidentialité.

## Tester le service localement

L’archive contient un serveur de démonstration local. Il renvoie une réponse fixe et ne fait appel à aucun modèle IA. Pour tester le parcours :

1. Ajoutez `assistant_endpoint = "/api/ask"` sous `[all]` dans `themes/ai/chrome/chrome.toml`.
2. Exécutez la commande de synchronisation, puis générez le site et copiez les ressources avec les commandes ci-dessus.
3. Lancez `python3 themes/ai/examples/assistant_demo.py`, puis ouvrez `http://127.0.0.1:8000/?open=ask`.
4. Posez une question : le panneau affiche une réponse de test. Arrêtez le serveur avec Ctrl+C.

Cet exemple écoute uniquement sur votre ordinateur. Pour un vrai modèle, implémentez le même contrat sur votre serveur avec les protections et la politique de confidentialité adaptées. Un hébergement statique ne peut pas exécuter ce service. En cas d’échec ou de délai dépassé, le panneau revient aux résultats locaux. Pour revenir au mode local seul, supprimez `assistant_endpoint` et synchronisez à nouveau.

## Publier et vérifier

Définissez `base_url` dans `themes/ai/ssg.toml` avec l’adresse HTTPS de votre site, régénérez-le et transférez le **contenu** de `public/ai/` vers votre hébergement statique. Configurez l’hébergement à la racine du domaine. Pour un sous-chemin, adaptez les URL relatives à la racine et testez-les. Le serveur Python local sert uniquement à prévisualiser le site.

Après publication, ouvrez les pages dans chaque langue, testez la recherche et la FAQ, puis vérifiez les liens et les URL canoniques et alternatives dans le code source. Si vous utilisez un service d’assistant, vérifiez sa réponse et le repli local avant de soumettre le plan de site aux outils de recherche.
