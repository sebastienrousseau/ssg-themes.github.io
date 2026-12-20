---
name: "Specification"
short_name: "Specification"
author: "Votre nom"
language: "fr-FR"
locale: "fr_FR"
theme_color: "#22242f"
img_origin: "https://cloudcdn.pro"
form_origin: "https://example.com"
org_type: "Organization"
org_name: "Votre organisation"
org_url: "https://example.com/"
copyright_year: "2026"
licence_note: "Publié sous licence MIT."
tagline: "Une petite bibliothèque, testée de près, qui lit les métadonnées d'un document et renvoie des valeurs typées, avec un outil en ligne de commande pour les scripts et l'intégration continue."
software_name: "yourlib"
software_language: "Rust"
software_runtime: "Rust 1.85 ou version ultérieure"
software_repo: "https://example.com/yourlib"
software_version: "1.0.0"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "Formats"
nav_1_url: "/fr/formats/"
nav_2_label: "Référence"
nav_2_url: "/fr/reference/"
nav_3_label: "Sécurité"
nav_3_url: "/fr/securite/"
nav_4_label: "FAQ"
nav_4_url: "/fr/questions-frequentes/"
nav_cta_label: "Démarrer"
nav_cta_url: "/fr/premiers-pas/"
foot_a_title: "Documentation"
foot_a_1_label: "Premiers pas"
foot_a_1_url: "/fr/premiers-pas/"
foot_a_2_label: "Formats pris en charge"
foot_a_2_url: "/fr/formats/"
foot_a_3_label: "Référence de l'API et des commandes"
foot_a_3_url: "/fr/reference/"
foot_a_4_label: "Questions fréquentes"
foot_a_4_url: "/fr/questions-frequentes/"
foot_b_title: "Projet"
foot_b_1_label: "À propos"
foot_b_1_url: "/fr/a-propos/"
foot_b_2_label: "Notes de version"
foot_b_2_url: "/fr/notes-de-version/"
foot_b_3_label: "Sécurité"
foot_b_3_url: "/fr/securite/"
foot_b_4_label: "Contact"
foot_b_4_url: "/fr/contact/"
foot_c_title: "Informations légales"
foot_c_1_label: "Confidentialité"
foot_c_1_url: "/fr/confidentialite/"
foot_c_2_label: "Flux RSS"
foot_c_2_url: "/rss.xml"
foot_c_3_label: "Plan du site"
foot_c_3_url: "/sitemap.xml"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
en_current: ""
fr_current: " aria-current=\"true\""
home_rel: "fr/"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Navigation principale"
label_theme: "Thème de couleur :"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_breadcrumb: "Fil d'Ariane"
label_home: "Accueil"
label_table: "Tableau"
slug_made_with: "fr/fait-avec-static-site-generator/"
label_search: "Rechercher"
label_search_placeholder: "Rechercher dans la documentation…"
label_search_close: "fermer"
label_search_navigate: "parcourir"
label_search_open: "ouvrir"
label_search_none: "Aucun résultat"
label_search_none_for: "Aucun résultat pour « %q »"
label_search_count_one: "%n résultat trouvé"
label_search_count: "%n résultats trouvés"
label_key_escape: "Échap"
label_key_enter: "Entrée"
label_table_scroll: "Tableau, défilement horizontal"
label_made_with: "Fait avec Static Site Generator"
translation_key: "formats"
title: "Formats pris en charge : en-têtes YAML, TOML et JSON"
description: "Les trois formats de métadonnées que lit Specification, la façon dont chacun est reconnu à son délimiteur, et comment choisir celui de vos documents."
keywords: "métadonnées de document, en-tête de métadonnées, yaml, toml, json, bibliothèque, ligne de commande"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
banner: "https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp"
banner_alt: "Documentation de Specification"
eyebrow: "Formats"
headline: "Les formats que lit Specification"
lead: "YAML, TOML et JSON, chacun reconnu à son délimiteur."
category: "Documentation"
changefreq: "monthly"
priority: "0.8"
schema_type: "WebPage"
---

Specification lit trois formats d'en-tête. Chacun est reconnu à son délimiteur, et tous trois produisent le même modèle de valeurs.

## YAML

Un bloc YAML se place entre deux lignes `---`, en tête du fichier :

<pre><code>---
title: Bonjour
tags: [notes, brouillon]
---
# Corps du document</code></pre>

## TOML

Un bloc TOML se place entre deux lignes `+++` :

<pre><code>+++
title = "Bonjour"
tags = ["notes", "brouillon"]
+++
# Corps du document</code></pre>

## JSON

Un en-tête JSON est un objet unique, placé au tout début du fichier :

<pre><code>{ "title": "Bonjour", "tags": ["notes", "brouillon"] }
# Corps du document</code></pre>

## Choisir un format

- Choisissez **YAML** quand des personnes modifient les fichiers à la main.
- Choisissez **TOML** pour des types explicites, sans règle d'indentation.
- Choisissez **JSON** quand un autre programme écrit les fichiers.
