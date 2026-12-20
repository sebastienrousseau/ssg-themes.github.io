---
form_origin: "https://example.com"
author: "SSG Theme Suite"
language: "fr"
lang_code: "FR"
lang_change: "Changer de langue"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
locale_path: "/docs/fr/"
base_path: "/docs/"
home_rel: "fr/"
en_current: ""
fr_current: " aria-current=\"true\""
slug_install: "installation"
slug_config: "configuration"
slug_ref: "reference"
slug_a11y: "accessibilite"
slug_changes: "notes-de-version"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Principal"
label_langs: "Langue"
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_docs: "Documentation"
label_docs_nav: "Sections de la documentation"
label_footer_nav: "Documentation"
label_project: "Projet"
label_crumbs: "Fil d'Ariane"
label_pager: "Page précédente et suivante"
label_prev: "Précédent"
label_next: "Suivant"
label_toc: "Sur cette page"
label_updated: "Mis à jour le"
label_edit: "Modifier cette page sur GitHub"
label_report: "Signaler un problème"
label_licence: "Licence"
label_copy: "Copier"
label_copied: "Copié"
nav_home: "Accueil"
nav_start: "Démarrer"
nav_guides: "Guides"
nav_ref: "Référence"
nav_changes: "Notes de version"
nav_install: "Installation"
nav_config: "Configuration"
nav_fields: "Clés de front matter"
nav_a11y: "Accessibilité"
grp_start: "Démarrer"
grp_guides: "Guides"
grp_ref: "Référence"
grp_releases: "Versions"
name: "Tarnel"
short_name: "Tarnel"
version_label: "v0.1.0"
footer_note: "Tarnel est une marque fictive d'exemple. Ces pages documentent le thème Docs pour Static Site Generator."
copyright: "© 2026 SSG Theme Suite. Sous licence MIT ou Apache-2.0."
screenshot_alt: "Le thème de portail Docs, à la marque fictive Tarnel : un accueil centré sur la recherche avec des cartes de sujets, et des pages avec navigation latérale et sommaire."
issues_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/issues"
licence_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/LICENSE-MIT"
security_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/SECURITY.md"
label_security: "Sécurité"
search_placeholder: "Rechercher dans la documentation"
date: "2026-12-20"
date_label: "20 décembre 2026"
title: "Notes de version | thème Docs pour SSG"
description: "Les notes de version du thème de documentation Docs : ce que chaque version a ajouté, modifié et corrigé, au format Keep a Changelog."
keywords: "notes de version thème docs, journal des modifications, versions thème de documentation"
translation_key: "changelog"
headline: "Ce qui a changé, version après version"
lead: "Chaque modification notable du thème, de la plus récente à la plus ancienne. Le format suit Keep a Changelog, et le fichier CHANGELOG.md du thème contient les mêmes entrées."
toc_1: "À paraître"
toc_1_id: "a-paraitre"
toc_2: "Version 0.1.0"
toc_2_id: "version-0-1-0"
toc_3: "À propos de ce format"
toc_3_id: "a-propos-de-ce-format"
cur_install: ""
cur_config: ""
cur_ref: ""
cur_a11y: ""
cur_changes: " aria-current=\"page\""
prev_href: "/docs/fr/accessibilite/"
prev_label: "Accessibilité"
next_href: "/docs/fr/"
next_label: "Accueil"
layout: "doc"
crumb: "Notes de version"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/fr/notes-de-version.md"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

## À paraître

### Modifié

- La page d'accueil devient un portail de documentation : d'abord un champ de recherche, puis des cartes de sujets, des tâches fréquentes, une démonstration de code et un dernier appel à l'action.
- Les pages de documentation regroupent la navigation latérale en Démarrer, Guides, Référence et Versions, et affichent sous le titre un badge de version et une date de mise à jour.
- La palette adopte un accent indigo. Chaque paire reste vérifiée au niveau WCAG AAA dans les deux thèmes de couleur.

### Ajouté

- Une page de référence du front matter et cette page de notes de version, en anglais et en français.
- Des onglets de code par plateforme, un bouton de copie sur chaque bloc de code, et des encadrés de remarque et de mise en garde.
- Les liens « Modifier cette page » et « Signaler un problème » à la fin de chaque page de documentation.

### Corrigé

- La barre de titre du terminal, sur la page d'accueil, s'arrêtait à mi-largeur de sa fenêtre.
- Les couleurs du code suivaient le système d'exploitation au lieu du choix clair ou sombre du thème.
- Les colonnes étroites des tableaux coupaient les mots en plein milieu, sur un écran de téléphone.

### Retiré

- La photographie d'illustration de la page d'accueil, remplacée par l'interface du thème lui-même.

## Version 0.1.0

Publiée le 30 août 2026.

- Première version : navigation latérale, sommaire de page, fil d'Ariane et liens nommés vers la page précédente et la suivante.
- Thèmes de couleur clair et sombre, chaque paire de jetons étant vérifiée au niveau WCAG AAA par `scripts/contrast.py`.
- Des cibles d'au moins 44 sur 44 pixels, des contenus en anglais et en français, et un contrat de front matter typé.

## À propos de ce format

Les entrées sont classées en Ajouté, Modifié, Corrigé et Retiré, selon [Keep a Changelog 1.1.0](https://keepachangelog.com/fr/1.1.0/). « À paraître » rassemble les changements fusionnés depuis la dernière version.
