---
name: "Journal"
short_name: "Journal"
title: "Accessibilité du site de journalisation | Journal"
description: "Comment le site de Journal est conçu et testé pour l'accessibilité, des tableaux de niveaux aux exemples de code, et comment signaler un obstacle."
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
headline: "L'accessibilité du site de Journal"
lead: "Le site vise le niveau AA des WCAG 2.2, avec un contraste de niveau AAA en mode clair comme en mode sombre."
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
## Que fait le site pour ses lecteurs ?

- Les exemples de code, comme le premier enregistrement structuré de la
  [page de démarrage](/fr/getting-started/), sont du texte que l'on peut
  copier et agrandir, pas des images.
- Les tableaux des niveaux et des options du [guide de l'API](/fr/guide/)
  sont de vrais tableaux avec des cellules d'en-tête : un lecteur d'écran
  annonce chaque colonne.
- Un lien d'évitement mène directement au contenu, et chaque page a un seul
  repère principal et des titres dans l'ordre.
- Le menu s'ouvre au clavier, et chacun de ses liens fonctionne aussi sans
  JavaScript.
- Textes et commandes respectent les rapports de contraste AAA dans les deux
  modes, et chaque cible tactile mesure au moins 44 sur 44 pixels CSS.
- Les pages se réorganisent jusqu'à 320 pixels CSS de large sans défilement
  horizontal.

## Comment est-ce testé ?

Chaque génération de la galerie de thèmes vérifie automatiquement, sur
chaque page, le contraste, la taille des cibles, l'ordre des titres, les
repères, la réorganisation et les noms accessibles. Un échec bloque la
publication.

## Un obstacle ?

Prévenez les mainteneurs par la [page contact](/fr/contact/) ou à
hello@example.com. Indiquez la page et ce qui vous a bloqué ; vous
recevrez une réponse.
