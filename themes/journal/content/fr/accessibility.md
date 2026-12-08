---
name: "Your library"
short_name: "Your library"
title: "Déclaration d'accessibilité | Your library"
description: "Comment ce site est conçu et vérifié pour l'accessibilité, et comment signaler un obstacle."
keywords: "accessibilité, wcag, déclaration d'accessibilité"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "accessibility"
schema: "page"
changefreq: "monthly"
eyebrow: "Accessibilité"
headline: "Déclaration d'accessibilité"
lead: "Ce site vise le niveau AA des WCAG 2.2, et le niveau AAA pour le contraste."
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
## Comment le site est-il conçu pour l'accessibilité ?

- Chaque page a un lien d'évitement, un seul repère principal et une
  hiérarchie de titres logique.
- Le menu et ses panneaux sont des boutons utilisables au clavier, et les
  liens qu'ils contiennent fonctionnent sans JavaScript.
- Les textes et les commandes respectent les rapports de contraste AAA en
  mode clair comme en mode sombre.
- Les cibles tactiles mesurent au moins 44 sur 44 pixels CSS.
- La mise en page s'adapte jusqu'à 320 pixels CSS sans défilement
  horizontal.

## Comment est-ce vérifié ?

Chaque génération lance des contrôles d'accessibilité automatiques sur
toutes les pages, et l'audit du générateur signale tout problème trouvé.

## Comment signaler un obstacle ?

Utilisez la [page contact](/fr/contact/) ou écrivez à hello@example.com.
Indiquez la page et ce qui vous a gêné ; vous recevrez une réponse.
