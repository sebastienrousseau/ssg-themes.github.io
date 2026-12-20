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
nav_feature_1_anchor: "journalisation-hors-du-fil-appelant"
nav_feature_1_title: "Journalisation hors du fil"
nav_feature_1_desc: "Un tampon circulaire côté appelant, le formatage en arrière-plan."
nav_feature_2_anchor: "formats-de-sortie-structures"
nav_feature_2_title: "Formats de sortie"
nav_feature_2_desc: "JSON, logfmt, OTLP et d'autres, par enregistrement."
nav_feature_3_anchor: "masquage"
nav_feature_3_title: "Masquage"
nav_feature_3_desc: "Jetons et e-mails masqués avant l'écriture."
nav_feature_4_anchor: "des-journaux-pour-les-agents-ia-via-mcp"
nav_feature_4_title: "Serveur MCP"
nav_feature_4_desc: "Les fichiers journaux comme outils pour les agents IA."
nav_start_desc: "Ajoutez la bibliothèque et écrivez un premier enregistrement."
nav_guide_desc: "Enregistrements, niveaux, formats et options de compilation."
nav_migration_desc: "Venir d'une autre bibliothèque de journalisation."
nav_performance_desc: "Ce que coûte un appel de journalisation à l'appelant."
footer_feature_1_anchor: "journalisation-hors-du-fil-appelant"
footer_feature_1_label: "Journalisation hors du fil"
footer_feature_2_anchor: "formats-de-sortie-structures"
footer_feature_2_label: "Formats de sortie"
footer_feature_3_anchor: "journaux-natifs-du-systeme"
footer_feature_3_label: "Journaux du système"
footer_feature_4_anchor: "masquage"
footer_feature_4_label: "Masquage"
footer_feature_5_anchor: "export-opentelemetry"
footer_feature_5_label: "Export OpenTelemetry"
footer_feature_6_anchor: "des-journaux-pour-les-agents-ia-via-mcp"
footer_feature_6_label: "Serveur MCP"
link_prefix: "/fr/"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Navigation principale"
label_home: "Accueil de Journal"
label_theme: "Thème"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
label_features: "Fonctionnalités"
label_features_menu: "Menu Fonctionnalités"
label_docs: "Documentation"
label_docs_menu: "Menu Documentation"
label_security: "Sécurité"
label_faqs: "FAQ"
label_migrate: "Migrer"
label_project: "Projet"
label_site: "Site"
label_getting_started: "Premiers pas"
label_api_guide: "Guide de l'API"
label_migration: "Migration"
label_performance: "Performances"
label_about: "À propos"
label_changelog: "Journal des modifications"
label_contributing: "Contribuer"
label_contact: "Contact"
label_accessibility: "Accessibilité"
label_privacy: "Confidentialité"
label_terms: "Conditions d'utilisation"
label_colophon: "Colophon"
label_sitemap: "Plan du site"
label_built_with: "Réalisé avec"
label_and: "et"
label_form_name: "Votre nom"
label_form_email: "Adresse e-mail"
label_form_email_hint: "Utilisée uniquement pour vous répondre."
label_form_message: "Votre message"
label_form_send: "Envoyer le message"
label_home_page: "Retour à l'accueil"
label_start: "Démarrer"
label_see_features: "Voir les fonctionnalités"
label_what_it_does: "Ce qu'il fait"
label_cards_lead: "Chaque carte ouvre sa section sur la page des fonctionnalités."
label_install: "Installation"
label_read_guide: "Lire le guide de démarrage"
label_in_numbers: "En chiffres"
label_platforms: "Plateformes et cibles"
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
