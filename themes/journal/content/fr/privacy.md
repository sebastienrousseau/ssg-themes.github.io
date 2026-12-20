---
name: "Journal"
short_name: "Journal"
title: "Confidentialité du site et de la bibliothèque | Journal"
description: "Ce que le site de Journal conserve sur ses visiteurs, ce que devient un message de contact et où la bibliothèque envoie ses enregistrements."
keywords: "confidentialité, politique de confidentialité"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "privacy"
schema: "page"
changefreq: "monthly"
eyebrow: "Confidentialité"
headline: "Ce que le site et la bibliothèque collectent"
lead: "Le site ne garde presque rien, et la bibliothèque n'envoie ses enregistrements que là où vous le configurez."
brand_name: "Journal"
brand_id: "your-library"
product_description: "Un exemple de bibliothèque de journalisation structurée : les enregistrements passent à un fil d'arrière-plan par un tampon circulaire et sont écrits dans le format choisi."
product_os: "Linux, macOS, Windows"
product_language: "Rust"
product_license: "[\"https://opensource.org/licenses/MIT\"]"
repo_url: "https://example.com/your-library/source/"
repo_label: "Code source"
package_url: "https://example.com/your-library/download/"
package_label: "Télécharger"
api_docs_url: "https://example.com/your-library/api/"
api_docs_label: "Référence de l'API"
manual_url: "https://example.com/your-library/manual/"
manual_label: "Manuel"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
licence_note: "Journal est un logiciel libre sous licence MIT."
form_origin: "https://example.com"
nav_feature_1_anchor: "logging-off-the-calling-thread"
nav_feature_1_title: "Journalisation hors du fil"
nav_feature_1_desc: "Un tampon circulaire côté appelant, le formatage en arrière-plan."
nav_feature_2_anchor: "structured-output-formats"
nav_feature_2_title: "Formats de sortie"
nav_feature_2_desc: "JSON, logfmt, OTLP et d'autres, par enregistrement."
nav_feature_3_anchor: "redaction"
nav_feature_3_title: "Masquage"
nav_feature_3_desc: "Jetons et e-mails masqués avant l'écriture."
nav_feature_4_anchor: "logs-for-ai-agents-over-mcp"
nav_feature_4_title: "Serveur MCP"
nav_feature_4_desc: "Les fichiers journaux comme outils pour les agents IA."
nav_start_desc: "Ajoutez la bibliothèque et écrivez un premier enregistrement."
nav_guide_desc: "Enregistrements, niveaux, formats et options de compilation."
nav_migration_desc: "Venir d'une autre bibliothèque de journalisation."
nav_performance_desc: "Ce que coûte un appel de journalisation à l'appelant."
footer_feature_1_anchor: "logging-off-the-calling-thread"
footer_feature_1_label: "Journalisation hors du fil"
footer_feature_2_anchor: "structured-output-formats"
footer_feature_2_label: "Formats de sortie"
footer_feature_3_anchor: "native-system-sinks"
footer_feature_3_label: "Journaux du système"
footer_feature_4_anchor: "redaction"
footer_feature_4_label: "Masquage"
footer_feature_5_anchor: "opentelemetry-export"
footer_feature_5_label: "Export OpenTelemetry"
footer_feature_6_anchor: "logs-for-ai-agents-over-mcp"
footer_feature_6_label: "Serveur MCP"
---
## Que conserve ce site ?

Un seul réglage : votre choix de thème clair, sombre ou système, gardé dans
le stockage local de votre navigateur. Aucun cookie, aucune mesure
d'audience.

## Que voit l'hébergeur ?

Les pages sont des fichiers statiques. L'hébergeur traite les données
techniques de toute requête web, comme votre adresse IP.

## Que devient un message de contact ?

Le formulaire envoie votre nom, votre adresse e-mail et votre message au
service de formulaires du site. Ils servent à vous répondre, et à rien
d'autre.

## Où la bibliothèque envoie-t-elle les enregistrements ?

Uniquement vers les destinations que vous configurez : le journal du
système, la sortie standard, un fichier, ou le collecteur OpenTelemetry
indiqué à l'exportateur. Rien ne part vers les mainteneurs. Les
enregistrements peuvent contenir des données personnelles : activez le
masquage et protégez les fichiers journaux comme les données qu'ils
décrivent.
