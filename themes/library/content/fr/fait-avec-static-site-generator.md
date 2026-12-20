---
name: "Voussoir"
short_name: "Voussoir"
title: "Fait avec Static Site Generator | Voussoir"
description: "La référence de l'API et le guide de migration de Voussoir sont générés par Static Site Generator et mis en page avec Skeletonic, sans code serveur."
keywords: "static site generator, skeletonic, thème library, colophon"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "made-with-static-site-generator"
schema: "page"
changefreq: "monthly"
eyebrow: "Colophon"
headline: "Comment le site Voussoir est construit"
lead: "Pourquoi la documentation d'une bibliothèque peut tenir dans quelques fichiers statiques."
brand_name: "Voussoir"
brand_word: "voussoir"
app_id: "app"
app_name: "Voussoir"
app_os: "Node.js 22 or newer, modern browsers"
app_language: "JavaScript"
app_version: "1.0.0"
app_license_url: "https://opensource.org/licenses/MIT"
app_license_url_alt: "https://www.apache.org/licenses/LICENSE-2.0"
repo_url: "https://example.com/source/"
download_url: "https://example.com/package/"
docs_url: "https://example.com/docs/"
package_url: "https://example.com/package/"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
nav_feature_1_path: "features/#es-modules"
nav_feature_2_path: "features/#typescript-types"
nav_feature_3_path: "features/#zero-dependencies"
nav_feature_4_path: "features/#runs-everywhere"
nav_doc_1_path: "getting-started/"
nav_doc_2_path: "documentation/"
nav_doc_3_path: "migration/"
nav_doc_4_path: "changelog/"
footer_feature_1_path: "features/#es-modules"
footer_feature_2_path: "features/#typescript-types"
footer_feature_3_path: "features/#zero-dependencies"
footer_feature_4_path: "features/#runs-everywhere"
footer_feature_5_path: "features/#small-bundle"
footer_feature_6_path: "features/#tested"
footer_doc_1_path: "documentation/"
footer_doc_2_path: "migration/"
app_description: "Une bibliothèque JavaScript d'exemple avec modules ES, types TypeScript et aucune dépendance d'exécution, pour Node.js et le navigateur."
repo_label: "Code source"
docs_label: "Documentation en ligne"
package_label: "Registre de paquets"
nav_feature_1_title: "Modules ES"
nav_feature_1_desc: "N'importez que ce que vous utilisez."
nav_feature_2_title: "Types TypeScript"
nav_feature_2_desc: "Les déclarations sont livrées dans le paquet."
nav_feature_3_title: "Aucune dépendance"
nav_feature_3_desc: "Rien d'autre à installer ni à auditer."
nav_feature_4_title: "Partout"
nav_feature_4_desc: "Node.js, navigateurs et workers."
nav_doc_1_title: "Premiers pas"
nav_doc_1_desc: "Installer et faire un premier appel."
nav_doc_2_title: "Référence de l'API"
nav_doc_2_desc: "Chaque export et option."
nav_doc_3_title: "Migration"
nav_doc_3_desc: "Passer depuis la version majeure précédente."
nav_doc_4_title: "Journal des modifications"
nav_doc_4_desc: "Les changements des dernières versions."
footer_feature_1_label: "Modules ES"
footer_feature_2_label: "Types TypeScript"
footer_feature_3_label: "Aucune dépendance"
footer_feature_4_label: "Partout"
footer_feature_5_label: "Paquet léger"
footer_feature_6_label: "Testée"
footer_doc_1_label: "Référence de l'API"
footer_doc_2_label: "Migration"
footer_tagline: "Contenu d'exemple du thème Library."
link_prefix: "/fr/"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Navigation principale"
label_home: "Accueil de Voussoir"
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
label_home_page: "Retour à l'accueil"
label_start: "Démarrer"
label_see_features: "Voir les fonctionnalités"
label_what_it_does: "Ce qu'il fait"
label_cards_lead: "Chaque carte ouvre sa section sur la page des fonctionnalités."
label_install: "Installation"
label_read_guide: "Lire le guide de démarrage"
label_in_numbers: "En chiffres"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

## Le générateur

Les pages Voussoir sont écrites en Markdown et construites par
[Static Site Generator](https://static-site-generator.com/) (SSG), un
générateur libre écrit en Rust, en HTML statique qui décrit la
bibliothèque en JSON-LD sur chaque page. Le générateur est développé
publiquement sur [GitHub](https://github.com/sebastienrousseau/static-site-generator).

## Le cadriciel CSS

Les cartes de fonctionnalités, le bloc d'installation et les tableaux de
l'API de Voussoir sont mis en page avec
[Skeletonic](https://skeletonic.com/), que le thème Library complète de
ses propres variables pour les deux modes de couleur.

## Rien à faire tourner sur un serveur

Le site n'a ni formulaire, ni base de données, ni code serveur : n'importe
quel hébergement statique peut le servir.

## Les contrôles de chaque construction

Le contraste est mesuré au niveau WCAG AAA dans les deux modes, les liens
sont suivis, les données structurées sont validées et chaque page tient
dans un budget de poids. Voussoir est un paquet fictif ; pour reprendre
ces gabarits dans un vrai projet, partez de
[la galerie de thèmes SSG](https://themes.static-site-generator.com/).
