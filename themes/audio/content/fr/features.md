---
name: "Audio"
short_name: "Audio"
title: "Fonctionnalités : capture, transcription, analyse | Audio"
description: "Ce que fait l'outil d'exemple : capture, transcription, analyse du signal, rapports, export et tableau de bord local."
keywords: "capture audio, transcription, sonie, spectre, rapport audio, export"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Fonctionnalités"
headline: "Ce que fait l'outil, et ses limites"
lead: "Chaque section explique la fonctionnalité, la commande qui la lance et ses limites."
nav_features: "true"
brand_name: "Audio"
brand_word: "audio"
app_id: "app"
app_name: "Audio"
app_os: "macOS, Linux, Windows"
app_language: "Python"
app_license_url: "https://opensource.org/licenses/MIT"
app_license_url_alt: "https://www.apache.org/licenses/LICENSE-2.0"
repo_url: "https://example.com/source/"
download_url: "https://example.com/download/"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
form_origin: "https://example.com"
nav_feature_1_path: "features/#capture"
nav_feature_2_path: "features/#transcription"
nav_feature_3_path: "features/#signal-analysis"
nav_feature_4_path: "features/#dashboard"
nav_doc_1_path: "getting-started/"
nav_doc_2_path: "documentation/"
nav_doc_3_path: "providers/"
nav_doc_4_path: "changelog/"
footer_feature_1_path: "features/#capture"
footer_feature_2_path: "features/#transcription"
footer_feature_3_path: "features/#signal-analysis"
footer_feature_4_path: "features/#reports"
footer_feature_5_path: "features/#export"
footer_feature_6_path: "features/#dashboard"
footer_doc_1_path: "documentation/"
footer_doc_2_path: "signal-views/"
app_description: "Un outil en ligne de commande et un tableau de bord local qui enregistrent l'audio, transcrivent la parole et mesurent le signal."
repo_label: "Code source"
nav_feature_1_title: "Capture"
nav_feature_1_desc: "Enregistrez depuis n'importe quelle entrée."
nav_feature_2_title: "Transcription"
nav_feature_2_desc: "Des transcriptions horodatées."
nav_feature_3_title: "Analyse du signal"
nav_feature_3_desc: "Niveaux, sonie et spectre."
nav_feature_4_title: "Tableau de bord"
nav_feature_4_desc: "Une interface web locale et une API REST."
nav_doc_1_title: "Premiers pas"
nav_doc_1_desc: "Installer et analyser un premier fichier."
nav_doc_2_title: "Référence"
nav_doc_2_desc: "Commandes et configuration."
nav_doc_3_title: "Moteurs"
nav_doc_3_desc: "Moteurs de traitement locaux et distants."
nav_doc_4_title: "Journal des modifications"
nav_doc_4_desc: "Les changements récents."
footer_feature_1_label: "Capture"
footer_feature_2_label: "Transcription"
footer_feature_3_label: "Analyse du signal"
footer_feature_4_label: "Rapports"
footer_feature_5_label: "Export"
footer_feature_6_label: "Tableau de bord"
footer_doc_1_label: "Référence"
footer_doc_2_label: "Vues du signal"
footer_tagline: "Contenu d'exemple du thème Audio."
link_prefix: "/fr/"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Navigation principale"
label_home: "Accueil d’Audio"
label_theme: "Thème"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
label_features: "Fonctionnalités"
label_features_menu: "Menu Fonctionnalités"
label_docs: "Documentation"
label_docs_menu: "Menu Documentation"
label_security: "Sécurité"
label_faqs: "FAQ"
label_providers: "Fournisseurs"
label_project: "Projet"
label_site: "Site"
label_getting_started: "Premiers pas"
label_about: "À propos"
label_changelog: "Journal des modifications"
label_contributing: "Contribuer"
label_contact: "Contact"
label_accessibility: "Accessibilité"
label_privacy: "Confidentialité"
label_terms: "Conditions d'utilisation"
label_colophon: "Colophon"
label_sitemap: "Plan du site"
label_built_with: "Réalisé avec"
label_and: "et"
label_form_name: "Votre nom"
label_form_email: "Adresse e-mail"
label_form_email_hint: "Utilisée uniquement pour vous répondre."
label_form_message: "Votre message"
label_form_send: "Envoyer le message"
label_home_page: "Retour à l'accueil"
label_start: "Démarrer"
label_see_features: "Voir les fonctionnalités"
label_what_it_does: "Ce qu'il fait"
label_cards_lead: "Chaque carte ouvre sa section sur la page des fonctionnalités."
label_install: "Installation"
label_read_guide: "Lire le guide de démarrage"
label_in_numbers: "En chiffres"
cta_label: "Installer"
cta_path: "getting-started/"
copyright_year: "2026"
copyright_holder: "Example Co"
copyright_url: "https://example.com/"
licence_note: "Contenu d'exemple sous licence MIT."
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
en_current: ''
fr_current: ' aria-current="true"'
---
<h2 id="capture">Capture</h2>

`audio record` enregistre depuis l'entrée par défaut, ou depuis le
périphérique indiqué avec `--device`. La durée, la fréquence
d'échantillonnage et le nombre de canaux sont des options ; un fichier de
réglages peut garder vos valeurs par défaut.

<h2 id="transcription">Transcription</h2>

`audio transcribe` transforme la parole en texte horodaté et écrit un
fichier `.txt` et un fichier `.json` à côté de l'audio. Le
[moteur](/fr/providers/) choisi fait la reconnaissance.

<h2 id="signal-analysis">Analyse du signal</h2>

`audio analyse` mesure les niveaux de crête et moyens, la sonie dans le
temps et un spectre de fréquences. Les mesures tournent toujours en local.
Le [guide des vues du signal](/fr/signal-views/) explique comment lire
chaque graphique.

<h2 id="reports">Rapports</h2>

Chaque analyse peut produire un rapport HTML avec la transcription, les
graphiques et un court résumé, dans un seul fichier à partager.

<h2 id="export">Export</h2>

`--format` écrit les résultats en CSV, en JSON ou en sous-titres.

<h2 id="dashboard">Tableau de bord</h2>

`audio serve` démarre une interface web locale et une API REST pour
enregistrer, analyser et parcourir les rapports. Il n'écoute que sur
localhost.
