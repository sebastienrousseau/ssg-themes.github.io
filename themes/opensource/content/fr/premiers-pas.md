---
name: "Opensource"
short_name: "Opensource"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
language: "fr-FR"
schema: "page"
translation_key: "getting-started"
title: "Premiers pas : installer et construire | Opensource"
description: "Installez Opensource, contrôlez le téléchargement, créez un projet, construisez-le et lancez les vérifications : d’une machine vierge au projet vérifié."
keywords: "installation, premiers pas, tutoriel, première construction"
layout: "page"
changefreq: "monthly"
eyebrow: "Tutoriel"
headline: "Votre premier projet avec Opensource"
lead: "D’une machine sans rien d’installé à un projet construit et vérifié, en cinq commandes."
nav_docs: "true"
crumb_label: "Premiers pas"
next_href: "documentation/"
next_label: "Référence des commandes"
edit_url: "https://example.com/opensource/source/edit/main/docs/fr/premiers-pas.md"
docs_nav: "true"
crumb_section_label: "Documentation"
crumb_section_href: "premiers-pas/"
issue_url: "https://example.com/opensource/source/issues/new"
pager: "true"
date_label: "26 octobre 2026"
brand_name: "Opensource"
nav_extra_label: "Versions"
nav_extra_url: "/fr/journal-des-modifications/"
nav_install_label: "Télécharger v2.1.0"
nav_install_href: "#download"
nav_repo_label: "Code source d’Opensource"
og_image: "https://cloudcdn.pro/stocks/images/digital-nodes-1200.webp"
og_image_width: "1200"
og_image_height: "672"
form_origin: "https://example.com"
app_id: "app"
app_name: "Opensource"
app_description: "Une application de bureau et un outil en ligne de commande libres et gratuits, qui construisent un projet, vérifient le résultat et signent chaque version."
app_os: "Linux, macOS, Windows"
app_language: "Rust"
app_price_currency: "EUR"
repo_url: "https://example.com/opensource/source/"
repo_label: "Code source"
package_url: "https://example.com/opensource/download/"
package_label: "Téléchargements"
api_url: "https://example.com/opensource/api/"
author_name: "Les mainteneurs d’Opensource"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
migration_label: "Guide de migration"
licence_href: "conditions/#la-licence-mit"
footer_tagline: "Une application et une ligne de commande libres et gratuites, qui construisent, vérifient et signent vos versions. Sous licence MIT, et gratuites pour de bon."
copyright_year: "2026"
copyright_url: "https://example.com/"
copyright_holder: "Les mainteneurs d’Opensource"
licence_note: "Opensource est un projet fictif d’exemple, libre et open source sous licence MIT."
label_skip: "Aller au contenu principal"
label_nav: "Navigation principale"
label_menu: "Menu"
label_features: "Fonctionnalités"
label_docs: "Docs"
label_community: "Communauté"
label_faq: "FAQ"
label_get_started: "Commencer"
label_reference: "Référence"
label_security: "Sécurité"
label_product: "Produit"
label_changelog: "Journal des modifications"
label_about: "À propos"
label_getting_started: "Premiers pas"
label_command_reference: "Référence des commandes"
label_api_reference: "Référence de l’API"
label_contributing: "Contribuer"
label_contact: "Contact"
label_governance: "Gouvernance"
label_licence: "Licence"
label_privacy: "Confidentialité"
label_accessibility: "Accessibilité"
label_colophon: "Colophon"
label_sitemap: "Plan du site"
label_project: "Projet"
label_site: "Site"
label_terms: "Conditions"
label_documentation: "Documentation"
label_verifying: "Vérifier les versions"
label_home: "Accueil"
label_prev: "Précédent"
label_next: "Suivant"
label_pager: "Pages précédente et suivante"
label_breadcrumb: "Fil d’Ariane"
label_last_updated: "Dernière mise à jour le"
label_edit_page: "Modifier cette page"
label_report_problem: "Signaler un problème sur cette page"
label_go_home: "Revenir à la page d’accueil"
label_your_name: "Votre nom"
label_email: "Adresse e-mail"
label_email_hint: "Utilisée uniquement pour répondre à votre demande."
label_message: "Message"
label_send: "Envoyer la demande"
label_new: "Nouveau"
label_projects: "Projets"
label_steps: "Étapes"
label_last_run: "Dernière exécution"
label_latest_version: "Dernière version"
label_latest_release: "Dernière version publiée"
label_facts: "Le projet en bref"
label_feature_col: "Fonctionnalité"
label_verify_download: "Vérifier un téléchargement"
label_read_changelog: "Lire tout le journal des modifications"
label_read_guide: "Lire le guide de démarrage"
label_see_features: "Voir ce qu’il sait faire"
label_read_security: "Lire la page Sécurité"
label_terminal: "Terminal"
label_copy: "Copier"
label_copied: "Copié"
label_copy_what: "la commande d’installation"
label_theme: "Thème de couleur"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
slug_features: "fonctionnalites/"
slug_getting_started: "premiers-pas/"
slug_contribute: "contribuer/"
slug_faqs: "questions-frequentes/"
slug_documentation: "documentation/"
slug_security: "securite/"
slug_changelog: "journal-des-modifications/"
slug_about: "a-propos/"
slug_migration: "migration/"
slug_contact: "contact/"
slug_accessibility: "accessibilite/"
slug_privacy: "confidentialite/"
slug_terms: "conditions/"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
app_license: '"https://opensource.org/licenses/MIT"'
en_current: ''
fr_current: ' aria-current="true"'
---
## Installer Opensource

Sous Linux ou macOS, le script d’installation télécharge le paquet adapté à
votre machine, vérifie sa signature et place `opensource` dans votre chemin :

```bash
curl -fsSL https://example.com/opensource/install.sh | sh
```

Sous Windows, dans PowerShell :

```powershell
irm https://example.com/opensource/install.ps1 | iex
```

Pour installer à la main, prenez le paquet de votre plateforme sur la
[page des téléchargements](https://example.com/opensource/download/) et
[vérifiez-le](/fr/securite/#verifier-un-telechargement) avant de le
décompresser. Puis contrôlez la version :

```bash
opensource --version
```

Vous préférez une fenêtre ? Le paquet de chaque plateforme contient aussi
l’application de bureau. Elle ouvre tout dossier qui contient un
`opensource.toml` et lance les mêmes étapes que les commandes ci-dessous.

## Créer un projet

```bash
opensource init mon-projet
cd mon-projet
```

`opensource init` écrit un `opensource.toml` avec des réglages par défaut
qui fonctionnent.

## Le construire

```bash
opensource build
```

## Le vérifier

```bash
opensource check
```

Corrigez chaque constat signalé, puis relancez la commande. En CI, le code
de sortie non nul arrête la tâche à votre place.

## Pour aller plus loin

Retrouvez chaque option dans la [référence des commandes](/fr/documentation/),
ou découvrez comment les versions sont [signées et vérifiées](/fr/securite/).
