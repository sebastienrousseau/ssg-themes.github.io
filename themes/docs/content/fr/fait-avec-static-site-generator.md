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
title: "Fait avec Static Site Generator | Docs Tarnel"
description: "Les parties de la documentation Tarnel que Static Site Generator compile, de la navigation latérale à llms.txt, et ce que Skeletonic met en page."
keywords: "colophon thème docs, static site generator, skeletonic"
translation_key: "made-with-static-site-generator"
headline: "La chaîne d’outils sous la doc Tarnel"
lead: "Une courte référence sur la chaîne d’outils sous cette documentation : ce qui la compile, ce qui la met en forme et où vit chaque projet."
cur_install: ""
cur_config: ""
cur_ref: ""
cur_a11y: ""
cur_changes: ""
prev_href: "/docs/fr/reference/"
prev_label: "Clés de front matter"
next_href: "/docs/fr/notes-de-version/"
next_label: "Notes de version"
layout: "page"
crumb: "Fait avec Static Site Generator"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/fr/accessibilite.md"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

## Étape de construction

| Entrée | Sortie |
| --- | --- |
| Pages Markdown avec en-tête | Un fichier HTML par page, en anglais et en français |
| Gabarits du thème | Navigation latérale, colonne de sommaire, onglets de code |
| Configuration du site | Plan du site et `llms.txt` |

[Static Site Generator](https://static-site-generator.com/) réalise tout ce tableau en une seule commande
et n’écrit que des fichiers statiques. Signalez un problème ou lisez le code
dans le [dépôt static-site-generator](https://github.com/sebastienrousseau/static-site-generator).

## Feuille de style

Encadrés, blocs de code, tableaux et grille à trois colonnes reposent sur
[Skeletonic](https://skeletonic.com/). Le thème Docs charge d’abord Skeletonic, puis son propre
`styles.css`, si bien qu’un site peut changer l’apparence de Tarnel sans
toucher à la base.

## À l’exécution

Aucun code serveur. La recherche, les boutons de copie et les onglets de
code sont de petits scripts servis depuis la même origine, et les pages
restent lisibles sans JavaScript.

Tarnel est un produit d’exemple. Comparez d’autres mises en page dans la
[galerie des thèmes SSG](https://themes.static-site-generator.com/).
