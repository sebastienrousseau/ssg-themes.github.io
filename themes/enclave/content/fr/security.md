---
name: "Enclave"
short_name: "Enclave"
title: "Modèle de menace et signalement de failles | Enclave"
description: "Ce contre quoi Enclave protège, des canaux auxiliaires temporels aux attaques à chiffrés choisis, ce qu'elle ne couvre pas, et le signalement."
keywords: "sécurité, signalement de vulnérabilité, modèle de menace, temps constant"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "fr-FR"
translation_key: "security"
schema: "page"
changefreq: "monthly"
eyebrow: "Sécurité"
headline: "Le modèle de sécurité d'Enclave"
lead: "La liste précise de ce que la bibliothèque protège et de ce qu'elle vous laisse, et comment signaler un problème."
nav_security: "true"
brand_name: "Enclave"
brand_id: "your-library"
product_description: "Un exemple de bibliothèque de cryptographie post-quantique qui implémente l'encapsulation de clé ML-KEM (FIPS 203)."
product_os: "Linux, macOS, Windows"
product_language: "Rust"
product_license: "[\"https://opensource.org/licenses/MIT\"]"
repo_url: "https://example.com/your-library/source/"
repo_label: "Code source"
package_url: "https://example.com/your-library/download/"
package_label: "Télécharger"
api_docs_url: "https://example.com/your-library/api/"
api_docs_label: "Référence de l'API"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
licence_note: "Enclave est un logiciel libre sous licence MIT."
form_origin: "https://example.com"
nav_feature_1_anchor: "encapsulation-de-cle-ml-kem"
nav_feature_1_title: "ML-KEM"
nav_feature_1_desc: "Trois jeux de paramètres derrière un seul trait."
nav_feature_2_anchor: "tests-a-reponse-connue"
nav_feature_2_title: "Tests à réponse connue"
nav_feature_2_desc: "Vérifiée avec les vecteurs de test publiés."
nav_feature_3_anchor: "arithmetique-en-temps-constant"
nav_feature_3_title: "Canaux auxiliaires temporels"
nav_feature_3_desc: "Ni branchement ni division sur les valeurs secrètes."
nav_feature_4_anchor: "webassembly-et-no-std"
nav_feature_4_title: "WebAssembly"
nav_feature_4_desc: "Des liaisons pour les navigateurs et JavaScript."
nav_start_desc: "Ajoutez la bibliothèque et faites un premier échange de clés."
nav_guide_desc: "Types, jeux de paramètres et options de compilation."
nav_migration_desc: "Passer d'une version de la bibliothèque à une autre."
nav_performance_desc: "Mesurer les temps sur votre matériel."
footer_feature_1_anchor: "encapsulation-de-cle-ml-kem"
footer_feature_1_label: "ML-KEM"
footer_feature_2_anchor: "tests-a-reponse-connue"
footer_feature_2_label: "Tests à réponse connue"
footer_feature_3_anchor: "arithmetique-en-temps-constant"
footer_feature_3_label: "Canaux auxiliaires temporels"
footer_feature_4_anchor: "aucun-code-unsafe"
footer_feature_4_label: "Aucun code unsafe"
footer_feature_5_anchor: "secrets-effaces-a-la-liberation"
footer_feature_5_label: "Secrets effacés"
footer_feature_6_anchor: "webassembly-et-no-std"
footer_feature_6_label: "WebAssembly"
link_prefix: "/fr/"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Navigation principale"
label_home: "Accueil de Enclave"
label_theme: "Thème de couleur :"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
label_reduce_motion: "Réduire les animations"
label_features: "Fonctionnalités"
label_features_menu: "Menu Fonctionnalités"
label_docs: "Documentation"
label_docs_menu: "Menu Documentation"
label_security: "Sécurité"
label_security_menu: "Menu Sécurité"
label_faqs: "FAQ"
label_faqs_menu: "Menu FAQ"
label_benchmarks: "Performances"
label_benchmarks_menu: "Menu Performances"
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
label_built_with: "Réalisé avec le"
label_form_name: "Votre nom"
label_form_email: "Adresse e-mail"
label_form_email_hint: "Utilisée uniquement pour vous répondre."
label_form_message: "Votre message"
label_form_send: "Envoyer le message"
label_home_page: "Retour à l'accueil"
label_breadcrumb: "Fil d'Ariane"
label_home_crumb: "Accueil"
label_start: "Démarrer"
label_what_it_does: "Ce qu'il fait"
label_install: "Installation"
label_read_guide: "Lire le guide de démarrage"
label_code_example: "Exemple : un secret partagé en dix lignes de Rust"
label_in_detail: "Enclave en détail"
---
## Couvert

- Les canaux auxiliaires temporels de la génération de clés, de
  l'encapsulation et de la décapsulation.
- Les attaques à chiffrés choisis, traitées par rejet implicite.
- Les secrets laissés en mémoire après usage.

## Non couvert

- L'analyse de consommation, l'injection de fautes et les autres attaques
  physiques.
- Un générateur aléatoire compromis ou faible fourni par l'appelant.
- La validation FIPS 140-3, qui porte sur un module entier et non sur une
  bibliothèque.

## Signaler une vulnérabilité

Écrivez à security@example.com et n'ouvrez pas de ticket public. Vous
recevrez un accusé de réception, et une version corrigée est publiée avant
que le problème ne soit rendu public.

## Vérifier une version

Chaque version est signée et livrée avec une nomenclature logicielle.
Vérifiez la signature avant de la déployer.
