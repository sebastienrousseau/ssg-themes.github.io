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
translation_key: "faqs"
title: "Questions fréquentes sur Specification"
description: "Réponses aux questions courantes sur Specification : formats, encodages, limites pour les fichiers non fiables, échappement, installation et licence."
keywords: "métadonnées de document, en-tête de métadonnées, yaml, toml, json, bibliothèque, ligne de commande"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "faqs"
banner: "https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp"
banner_alt: "Documentation de Specification"
eyebrow: "Questions"
headline: "Vos questions sur Specification"
lead: "Des réponses courtes sur les formats, la sécurité et l'usage quotidien."
category: "Documentation"
changefreq: "monthly"
priority: "0.8"
schema_type: "FAQPage"
---

<section class="faq" aria-labelledby="faq-formats">
<h2 id="faq-formats" class="faq-title">Formats</h2>
<div class="faq-list">
<details class="faq-item"><summary>Quels formats sait-elle lire ?</summary><div class="faq-answer"><p>Le YAML entre deux délimiteurs <code>---</code>, le TOML entre deux délimiteurs <code>+++</code>, et un objet JSON placé en tête de fichier.</p></div></details>
<details class="faq-item"><summary>Gère-t-elle les indicateurs d'ordre des octets et les fins de ligne Windows ?</summary><div class="faq-answer"><p>Oui. Un indicateur d'ordre des octets (BOM) en tête de fichier est ignoré, et les fins de ligne <code>\n</code> comme <code>\r\n</code> sont acceptées.</p></div></details>
<details class="faq-item"><summary>Copie-t-elle le corps du document ?</summary><div class="faq-answer"><p>Non. Le corps est renvoyé sous forme de tranche de votre entrée.</p></div></details>
</div>
</section>

<section class="faq" aria-labelledby="faq-security">
<h2 id="faq-security" class="faq-title">Sécurité</h2>
<div class="faq-list">
<details class="faq-item"><summary>Comment limiter les fichiers non fiables ?</summary><div class="faq-answer"><p>Passez des options fixant une profondeur maximale et un nombre maximal de clés ; un fichier qui dépasse l'une de ces limites renvoie une erreur.</p></div></details>
<details class="faq-item"><summary>Les balises meta sont-elles échappées ?</summary><div class="faq-answer"><p>Oui. Chaque valeur est échappée pour le HTML avant d'être écrite dans une balise.</p></div></details>
</div>
</section>

<section class="faq" aria-labelledby="faq-usage">
<h2 id="faq-usage" class="faq-title">Utilisation</h2>
<div class="faq-list">
<details class="faq-item"><summary>Comment l'ajouter à un projet ?</summary><div class="faq-answer"><p>Ajoutez le paquet avec votre gestionnaire de paquets, puis appelez <code>split</code> sur un document.</p></div></details>
<details class="faq-item"><summary>L'outil en ligne de commande est-il obligatoire ?</summary><div class="faq-answer"><p>Non. La compilation par défaut ne contient que la bibliothèque.</p></div></details>
<details class="faq-item"><summary>Sous quelle licence est-elle publiée ?</summary><div class="faq-answer"><p>Sous licence MIT.</p></div></details>
</div>
</section>
