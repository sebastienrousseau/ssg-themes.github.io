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
title: "Référence du front matter | thème Docs pour SSG"
description: "Chaque clé de front matter lue par les gabarits du thème Docs : ce qu'elle règle, quelles pages en ont besoin et la version qui l'a ajoutée."
keywords: "front matter thème docs, clés front matter ssg, référence thème de documentation"
translation_key: "reference"
headline: "Clés de front matter"
lead: "Les gabarits ne lisent que le front matter : cette liste est donc à la fois la surface de configuration et la liste de contrôle des traductions. Les clés marquées « À paraître » arrivent avec la prochaine version."
toc_1: "Clés communes à toutes les pages"
toc_1_id: "cles-communes-a-toutes-les-pages"
toc_2: "Clés des pages de documentation"
toc_2_id: "cles-des-pages-de-documentation"
toc_3: "Clés de la page d'accueil"
toc_3_id: "cles-de-la-page-d-accueil"
cur_install: ""
cur_config: ""
cur_ref: " aria-current=\"page\""
cur_a11y: ""
cur_changes: ""
prev_href: "/docs/fr/configuration/"
prev_label: "Configuration"
next_href: "/docs/fr/accessibilite/"
next_label: "Accessibilité"
layout: "doc"
crumb: "Clés de front matter"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/fr/reference.md"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

## Clés communes à toutes les pages

L'en-tête, le pied de page et l'en-tête HTML les lisent : chaque page les définit donc. `content/content.schema.toml` les déclare obligatoires, et `ssg` nomme celle qui manque au moment de la construction.

| Clé | Ce qu'elle règle | Depuis |
| --- | --- | --- |
| `title`, `description` | Le titre de la page et sa méta-description | 0.1.0 |
| `name` | Le nom de la marque dans l'en-tête et le pied de page | 0.1.0 |
| `version_label` | Le badge de version près de la marque et sur chaque page | À paraître |
| `locale_path`, `base_path` | Les racines des liens pour cette langue et pour les fichiers partagés | 0.1.0 |
| `nav_start`, `nav_guides`, `nav_ref`, `nav_changes` | Les quatre libellés de la navigation principale | À paraître |
| `label_copy`, `label_copied` | Le bouton de copie et sa confirmation | À paraître |
| `issues_href`, `licence_href` | Les destinations de « Signaler un problème » et « Licence » | À paraître |
| `translation_key` | Associe une page à ses traductions pour `hreflang` | 0.1.0 |

## Clés des pages de documentation

Les pages qui utilisent `layout: "doc"` y ajoutent celles-ci.

| Clé | Ce qu'elle règle | Depuis |
| --- | --- | --- |
| `crumb` | Le nom de la page courante dans le fil d'Ariane | À paraître |
| `toc_1` à `toc_3`, avec `_id` | La liste « Sur cette page » et ses ancres | 0.1.0 |
| `cur_install` et les autres clés `cur_` | Le lien de la navigation latérale qui porte `aria-current` | 0.1.0 |
| `prev_href`, `next_href` et leurs libellés | Les liens nommés vers la page précédente et la suivante | 0.1.0 |
| `date`, `date_label` | La date de mise à jour, lisible par machine et telle qu'affichée | À paraître |
| `edit_href` | Le lien « Modifier cette page » | À paraître |

## Clés de la page d'accueil

La page d'accueil utilise `layout: "index"`.

| Clé | Ce qu'elle règle | Depuis |
| --- | --- | --- |
| `headline`, `lead` | Le titre principal et sa promesse en une phrase | 0.1.0 |
| `search_placeholder` | Le texte du champ de recherche principal | À paraître |
| `t1_h` à `t5_h`, avec `_kind` et `_body` | Les cinq cartes de sujets | À paraître |
| `task_1` à `task_4`, avec `_href` | Les liens des tâches fréquentes | À paraître |
| `tab_1`, `tab_2`, avec `_code` | Les deux onglets de la démonstration de code | À paraître |
