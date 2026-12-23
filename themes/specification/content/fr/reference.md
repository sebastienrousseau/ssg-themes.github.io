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
translation_key: "reference"
title: "Référence de l'API et des commandes de Specification"
description: "Les fonctions qu'expose Specification, ce que chacune renvoie, et les options de l'outil en ligne de commande, avec un court exemple pour chaque appel."
keywords: "métadonnées de document, en-tête de métadonnées, yaml, toml, json, bibliothèque, ligne de commande"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
banner: "https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp"
banner_alt: "Documentation de Specification"
eyebrow: "Référence"
headline: "Référence de l'API et des commandes"
lead: "Chaque fonction publique et chaque option de la ligne de commande."
category: "Documentation"
changefreq: "monthly"
priority: "0.8"
schema_type: "WebPage"
---

La bibliothèque expose quelques petites fonctions, qui renvoient toutes un résultat au lieu de paniquer sur une entrée invalide.

<div class="step-item">
<div class="step-header"><span class="step-badge">01</span><h2 class="step-title">Fonctions de la bibliothèque</h2></div>
<div class="table-responsive my-3">
<table class="visage-table">
<thead><tr><th>Fonction</th><th>Renvoie</th><th>Description</th></tr></thead>
<tbody>
<tr><td><code>split</code></td><td>l'en-tête et le corps</td><td>Trouve le délimiteur et renvoie les deux moitiés sous forme de tranches de l'entrée.</td></tr>
<tr><td><code>detect</code></td><td>le format</td><td>Lit le délimiteur et indique le format de l'en-tête.</td></tr>
<tr><td><code>parse_with</code></td><td>les valeurs</td><td>Analyse un en-tête dans les limites que vous fixez.</td></tr>
<tr><td><code>to_meta</code></td><td>du HTML</td><td>Produit les valeurs sous forme de balises <code>&lt;meta&gt;</code> échappées.</td></tr>
</tbody>
</table>
</div>
</div>

<div class="step-item">
<div class="step-header"><span class="step-badge">02</span><h2 class="step-title">Outil en ligne de commande</h2></div>
<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">terminal : yourlib --help</span>
</div>
<div class="terminal-body">
<div class="t-line"><span class="t-prompt">$</span>yourlib read &lt;fichier&gt; [--format json|yaml|toml] [--output &lt;chemin&gt;]</div>
<div class="t-line"><span class="t-prompt">$</span>yourlib check &lt;répertoire&gt; [--max-depth 8] [--max-keys 64]</div>
</div>
</div>
</div>
