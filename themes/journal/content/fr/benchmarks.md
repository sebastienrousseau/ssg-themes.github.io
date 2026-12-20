---
name: "Journal"
short_name: "Journal"
title: "Mesurer le coût d'un appel de journalisation | Journal"
description: "Comment mesurer le temps qu'un appel de Journal prend au fil appelant, pour un enregistrement gardé ou filtré, et la saturation du tampon."
keywords: "mesures de performance, performances, latence de journalisation"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "benchmarks"
schema: "page"
changefreq: "monthly"
eyebrow: "Performances"
headline: "Ce qu'un appel coûte à l'appelant"
lead: "L'appelant ne paie que le test du niveau et une copie dans le tampon circulaire : c'est ce que mesurent les bancs d'essai."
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
## Quelles durées comptent ?

Le temps entre l'appel et son retour sur le fil appelant. Les bancs d'essai
mesurent deux cas : un enregistrement sous le seuil de niveau, écarté après
une seule comparaison, et un enregistrement gardé puis copié dans le tampon
circulaire. Le formatage et les écritures ont lieu sur le fil
d'arrière-plan et sont mesurés à part.

## Comment les lancer ?

```sh
cargo bench
```

Fermez d'abord les autres programmes, pour que le fil d'arrière-plan ne
dispute pas un cœur, et lancez chaque mesure plusieurs fois.

## Que se passe-t-il sous charge ?

Un second banc d'essai journalise depuis plusieurs fils à la fois et compte
les fois où le tampon était plein. Si ce nombre n'est pas nul sur votre
matériel, agrandissez le tampon ou réduisez le volume d'enregistrements
`debug`.

## Pourquoi aucun chiffre n'est-il publié ici ?

Les durées dépendent du processeur, du système et de la destination.
Mesurez sur la machine qui fera tourner votre programme.
