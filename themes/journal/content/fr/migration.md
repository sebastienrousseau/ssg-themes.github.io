---
name: "Journal"
short_name: "Journal"
title: "Migrer depuis une façade de journalisation | Journal"
description: "Comment faire passer vos appels existants par Journal grâce au pont de façade, la correspondance des niveaux et la mise à jour de 1.0 vers 1.1."
keywords: "migration, journalisation, mise à jour"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "migration"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "Faire passer vos appels par Journal"
lead: "Gardez vos appels actuels, faites-les passer par Journal, puis réécrivez-les à votre rythme."
nav_migration: "true"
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
## Brancher une façade existante

Activez l'option de pont et initialisez Journal au démarrage. Les appels
faits par la façade de journalisation arrivent alors comme des
enregistrements Journal, avec leur niveau et leur cible conservés en champs.

## Correspondance des niveaux

| Niveau de la façade | Niveau de Journal |
| :--- | :--- |
| `error` | `error` |
| `warn` | `warn` |
| `info` | `info` |
| `debug`, `trace` | `debug`, `trace` |

## Un module à la fois

Réécrivez les appels d'un module avec le constructeur d'enregistrements,
pour qu'ils portent des champs typés, et laissez le reste sur le pont
jusqu'à ce que vous y arriviez.

## De 1.0 à 1.1

Aucune modification de code n'est nécessaire. Le masquage s'applique
désormais avant chaque destination : les fichiers journaux sur disque sont
nettoyés eux aussi. Consultez l'[historique des versions](/fr/changelog/)
avant chaque mise à jour.
