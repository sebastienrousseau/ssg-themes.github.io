---
name: "Journal"
short_name: "Journal"
title: "Sécurité et signalement de failles | Journal"
description: "Comment signaler en privé une faille de Journal, comment le moteur et les analyseurs sont testés, et comment garder vos journaux sans données personnelles."
keywords: "sécurité, signalement de vulnérabilité, fuzzing, versions signées"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "security"
schema: "page"
changefreq: "monthly"
eyebrow: "Sécurité"
headline: "Protéger Journal et vos journaux"
lead: "Comment signaler un problème, comment la bibliothèque est testée, et ce qui reste à votre charge."
nav_security: "true"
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
## Signaler une vulnérabilité

Écrivez à security@example.com, pas dans le suivi public des tickets. Vous
recevrez un accusé de réception, et une version corrigée est publiée avant
que le problème ne soit rendu public.

## Comment la bibliothèque est-elle testée ?

- Le moteur à tampon circulaire passe un vérificateur de modèle de
  concurrence.
- Chaque analyseur, y compris les lecteurs de fichiers journaux des outils
  en ligne de commande, est soumis au fuzzing.
- Le code unsafe est interdit dans tout l'espace de travail.

## Ce qui reste à votre charge

Les journaux accumulent vite des données personnelles. Activez le masquage,
ajoutez des motifs pour vos propres identifiants, et protégez les fichiers
journaux comme les données qu'ils décrivent.

## Vérifier une version

Chaque version est signée et livrée avec une nomenclature logicielle.
Vérifiez la signature avant de déployer.
