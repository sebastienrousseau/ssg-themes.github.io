---
name: "Journal"
short_name: "Journal"
title: "Guide de l'API : enregistrements et niveaux | Journal"
description: "Comment s'articule l'API de Journal : construire un enregistrement, choisir un niveau et un format, et les options qui ajoutent des destinations."
keywords: "guide de l'API, niveaux de journalisation, formats, options de compilation"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "guide"
schema: "page"
changefreq: "monthly"
eyebrow: "Guide de l'API"
headline: "Enregistrements, niveaux et destinations"
lead: "Les éléments entre lesquels choisir, avec la référence complète en fin de page."
nav_docs: "true"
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
## Construire un enregistrement

Partez d'un niveau (`Log::info`, `Log::warn`, etc.), ajoutez un composant et
des attributs avec `component` et `with`, puis envoyez-le avec `fire`.

## Niveaux

| Niveau | À utiliser pour |
| :--- | :--- |
| `trace`, `debug` | Le détail destiné aux développeurs |
| `info` | Les événements normaux à conserver |
| `warn` | Un imprévu que le programme a géré |
| `error` | Une défaillance qui demande une action |

## Formats

Choisissez un format par enregistrement avec `format`, ou une fois pour
toutes avec la variable d'environnement `LOG_FORMAT`.

## Options de compilation

| Option | Par défaut | Ce qu'elle ajoute |
| :--- | :--- | :--- |
| `std` | Oui | Le fil d'arrière-plan et les journaux du système |
| `redact` | Non | Le masquage des secrets et des données personnelles |
| `otlp` | Non | L'export en OTLP/HTTP |

## Où est la référence complète ?

Dans la [référence de l'API](https://example.com/your-library/api/) et le
[manuel](https://example.com/your-library/manual/).
