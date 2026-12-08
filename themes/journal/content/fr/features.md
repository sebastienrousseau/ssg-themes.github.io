---
name: "Your library"
short_name: "Your library"
title: "Fonctionnalités | Your library"
description: "Ce que fait Your library : journalisation hors du fil appelant, formats structurés, journaux du système, masquage, export OpenTelemetry, serveur MCP et outils en ligne de commande."
keywords: "journalisation structurée, formats de sortie, masquage, opentelemetry, mcp"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Fonctionnalités"
headline: "Ce que fait Your library"
lead: "Chaque section présente une partie de la bibliothèque et son usage."
nav_features: "true"
brand_name: "Your library"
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
licence_note: "Your library est un logiciel libre sous licence MIT."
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
## Journalisation hors du fil appelant

Un appel vérifie le niveau, copie l'enregistrement dans un tampon circulaire
de taille fixe et rend la main. Un fil d'arrière-plan vide le tampon, formate
chaque enregistrement et fait les entrées-sorties : un disque lent ne bloque
jamais l'appelant.

## Formats de sortie structurés

Chaque enregistrement porte des attributs typés et s'écrit en JSON, NDJSON,
logfmt, OTLP, Common Log Format ou un autre format pris en charge, choisi par
enregistrement ou une fois pour tout le programme.

## Journaux natifs du système

Sur macOS, les enregistrements vont au journal unifié, sur Linux à journald,
et ailleurs sur la sortie standard. Fichiers et destinations sur mesure se
configurent en un appel.

## Masquage

Numéros de carte, jetons, adresses e-mail et IP sont remplacés par
`[REDACTED]` avant qu'un enregistrement n'atteigne une destination. Ajoutez
vos propres motifs pour le reste.

## Export OpenTelemetry

L'exportateur regroupe les enregistrements et les envoie en OTLP/HTTP à un
collecteur OpenTelemetry local, qui les transmet à votre service.

## Des journaux pour les agents IA via MCP

Un serveur MCP expose les fichiers journaux comme outils : suivre, filtrer,
chercher et résumer, sur stdio ou HTTP.

## Outils en ligne de commande

`your-library` filtre et convertit les fichiers journaux, et
`your-library-report` les résume par niveau et par composant.
