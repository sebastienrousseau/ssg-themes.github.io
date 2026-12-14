---
title: "Avela | Modèle de documentation pour assistant IA"
description: "Créez la documentation d’un assistant IA auto-hébergé avec des guides consultables, un exemple de terminal et des pages adaptées aux écrans."
keywords: "assistant ia, auto-hébergé, messagerie, fournisseurs de modèles, approbations"
author: "Your Organisation"
date: "2026-12-08"
layout: "index"
language: "fr"
locale: "fr_FR"
name: "Avela"
category: "accueil"
translation_key: "home"
hero_lead: "Avela est un modèle de documentation pour assistant IA auto-hébergé. Guidez votre équipe dans le choix d’un modèle, la connexion des messageries et les autorisations."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
brand_mark: "A"
brand_logo: "/avela-mark.svg"
brand_strong: "Avela"
brand_rest: ""
title_suffix: " · Avela"
theme_color: "#1a3a8a"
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
jsonld_kind: ""
top_1_label: "Source"
top_1_url: "https://example.com/source"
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
footer_note: "Pages légères · polices d’une seule origine · aucune télémétrie · <a href=\"/configuration/\">empreinte carbone</a>"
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
t_tab_ask: "Demander à l’IA"
t_close: "Fermer"
t_search_query: "Recherche"
t_search_placeholder: "Rechercher dans toutes les pages…"
t_search_hint: "Saisissez votre recherche. Les résultats sont classés hors ligne, dans votre navigateur."
t_no_match: "Aucun résultat. Essayez une autre formulation."
t_ask_label: "Posez une question sur la documentation"
t_ask_placeholder: "Par exemple : comment connecter une application de messagerie ?"
t_ask_button: "Demander"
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
hero_eyebrow: "Modèle de documentation pour assistant IA"
hero_title: "Une place pour les bonnes réponses."
cta_1_label: "Commencer →"
cta_1_url: "/fr/getting-started/"
cta_2_label: "Voir le code source"
cta_2_url: "https://example.com/source"
badge_1: "Applications de messagerie"
badge_2: "Plusieurs fournisseurs de modèles"
badge_3: "Approbation des outils"
badge_4: "Recherche hors ligne"
badge_5: "Premiers pas"
badge_6: "Guide de configuration"
# End of theme chrome.
---

<section class="landing-features" aria-labelledby="features-heading">
<h2 class="visually-hidden" id="features-heading">Fonctionnalités</h2>
<article class="landing-feature"><span class="landing-feature-icon" aria-hidden="true" data-icon="◐"></span><h3>Là où votre équipe discute</h3><p>Connectez les applications de messagerie que votre équipe utilise déjà. Un seul assistant répond dans chaque canal activé, et nulle part ailleurs.</p></article>
<article class="landing-feature"><span class="landing-feature-icon" aria-hidden="true" data-icon="⚙"></span><h3>Le modèle de votre choix</h3><p>Choisissez un fournisseur hébergé ou exécutez votre propre modèle. Changez de fournisseur dans la configuration, sans toucher à vos flux.</p></article>
<article class="landing-feature"><span class="landing-feature-icon" aria-hidden="true" data-icon="✓"></span><h3>Des approbations maîtrisées</h3><p>Chaque outil est listé, et ceux qui modifient quelque chose attendent l’accord d’une personne.</p></article>
</section>

## Exemple d’installation

Cette commande utilise une adresse fictive. Remplacez-la par l’adresse de publication de votre produit.

```sh
curl -LO https://example.com/releases/assistant-1.0.0.tar.gz
tar -xzf assistant-1.0.0.tar.gz && ./assistant chat
```

## Pour aller plus loin

<div class="landing-links">
<a class="landing-link-card" href="/fr/getting-started/"><h3>Premiers pas</h3><p>Installer, connecter une messagerie et tenir une première conversation.</p></a>
<a class="landing-link-card" href="/configuration/" hreflang="en"><h3>Configuration (en anglais)</h3><p>Tous les réglages dans un seul fichier, avec leur valeur par défaut.</p></a>
</div>
