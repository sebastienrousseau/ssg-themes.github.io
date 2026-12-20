---
name: "Spectrum"
short_name: "Spectrum"
title: "Référence des commandes et des réglages | Spectrum"
description: "Chaque commande de Spectrum, de record et transcribe à report, export et serve, et les réglages .env qui choisissent le moteur et le dossier de sortie."
keywords: "commandes outil audio, configuration, référence"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "documentation"
schema: "page"
changefreq: "monthly"
eyebrow: "Référence"
headline: "Commandes et configuration"
lead: "Les commandes de l'outil d'exemple, puis les réglages qu'il lit."
nav_docs: "true"
brand_name: "Spectrum"
brand_word: "spectrum"
app_id: "app"
app_name: "Spectrum"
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
footer_doc_2_path: "providers/"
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
footer_doc_2_label: "Moteurs"
footer_tagline: "Contenu d'exemple du thème Spectrum."
---
## Commandes

| Commande | Rôle |
| :--- | :--- |
| `record` | Enregistre depuis un périphérique d'entrée |
| `transcribe` | Transforme la parole en texte |
| `analyse` | Mesure niveaux, sonie et spectre |
| `report` | Écrit un rapport HTML |
| `export` | Écrit du CSV, du JSON ou des sous-titres |
| `serve` | Démarre le tableau de bord local |

## Configuration

Les réglages viennent d'un fichier `.env` dans le dossier de travail :

| Réglage | Défaut | Sens |
| :--- | :--- | :--- |
| `ENGINE` | `local` | Le [moteur](/fr/providers/) qui transcrit |
| `ENGINE_KEY` | aucune | Clé d'API d'un moteur distant |
| `OUTPUT_DIR` | `reports` | Où les résultats sont écrits |
