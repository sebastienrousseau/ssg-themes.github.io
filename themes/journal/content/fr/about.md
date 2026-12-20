---
name: "Journal"
short_name: "Journal"
title: "Qui maintient la bibliothèque | Journal"
description: "Qui écrit Journal, l'exemple de bibliothèque de journalisation structurée, comment ses versions sont numérotées et où trouver son code source."
keywords: "à propos, bibliothèque de journalisation, mainteneurs"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "about"
schema: "page"
changefreq: "monthly"
eyebrow: "À propos"
headline: "Qui développe Journal"
lead: "Une bibliothèque de journalisation structurée pour Rust, développée en public par une petite équipe de mainteneurs."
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
## Qui écrit Journal ?

Journal est maintenue par l'équipe d'Example Co, une entreprise fictive
créée pour cet exemple, avec des contributeurs extérieurs. L'historique du
dépôt crédite chaque personne dont une modification a été intégrée.

## Le projet en bref

| | |
| :--- | :--- |
| **Langage** | Rust |
| **Licence** | MIT |
| **Code source** | [Dépôt du code source de Journal](https://example.com/your-library/source/) |
| **Référence de l'API** | [Référence de l'API de Journal](https://example.com/your-library/api/) |
| **Questions** | La [page contact](/fr/contact/) |
| **Vulnérabilités** | Signalées en privé, comme l'explique la [page sécurité](/fr/security/) |

## Comment les versions sont-elles numérotées ?

Journal suit le versionnage sémantique. Une version mineure peut ajouter une
destination, un format ou un type de champ ; seule une version majeure
modifie l'API des enregistrements. Chaque version est décrite dans
l'[historique des versions](/fr/changelog/), et ce qui demande un travail de
votre part figure dans le [guide de migration](/fr/migration/).
