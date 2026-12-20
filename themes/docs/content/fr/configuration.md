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
title: "Guide de configuration | thème Docs pour SSG"
description: "Configurez le thème de documentation Docs : libellés en front matter, nouvelles langues par dossier et jetons de couleur vérifiés en AAA."
keywords: "configurer thème docs, i18n ssg, libellés de navigation documentation"
translation_key: "config"
headline: "Configurer le thème"
lead: "Chaque chaîne visible provient du front matter et non du balisage : c'est ce qui fait d'une nouvelle langue un répertoire plutôt qu'un fork."
toc_1: "Front matter"
toc_1_id: "front-matter"
toc_2: "Ajouter une langue"
toc_2_id: "ajouter-une-langue"
toc_3: "Jetons de couleur"
toc_3_id: "jetons-de-couleur"
cur_install: ""
cur_config: " aria-current=\"page\""
cur_ref: ""
cur_a11y: ""
cur_changes: ""
prev_href: "/docs/fr/installation/"
prev_label: "Installation"
next_href: "/docs/fr/reference/"
next_label: "Clés de front matter"
layout: "doc"
crumb: "Configuration"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/fr/configuration.md"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

## Front matter

Aucun gabarit ne contient de phrase en dur. Les libellés de navigation, le texte des boutons, le nom du fil d'Ariane et jusqu'au mot « Copier » des blocs de code sont des clés de front matter : traduire le thème n'implique jamais de modifier du HTML.

```yaml
nav_install: "Installation"
label_toc: "Sur cette page"
label_copy: "Copier"
```

<div class="callout callout-caution" role="note">
<p><strong class="callout-h">Attention</strong> Une clé dont chaque page a besoin est déclarée obligatoire dans <code>content/content.schema.toml</code>, et <code>ssg</code> la nomme si elle manque. Toute autre clé omise s'affiche vide au lieu de revenir à l'anglais : vérifiez donc chaque nouvelle page avec la <a href="/docs/fr/reference/">référence du front matter</a>.</p>
</div>

## Ajouter une langue

Déclarez la langue dans `ssg.toml` :

```toml
[i18n]
default_locale = "en"
locales = ["en", "fr", "de"]
url_prefix = "sub_path"
```

Ajoutez ensuite `content/de/`, un fichier par page. Chaque page porte une `translation_key` ; les pages qui partagent une clé sont considérées comme des traductions l'une de l'autre, ce qui produit les alternates `hreflang`. La validation du dépôt échoue si une clé ne se résout pas dans chaque langue déclarée.

La langue par défaut est servie depuis la racine et chaque autre langue depuis son propre préfixe : `/`, `/fr/` et `/de/` sont de vrais chemins, avec de vrais alternates.

## Jetons de couleur

La couleur est déclarée une seule fois, en propriétés personnalisées, et nulle part ailleurs :

```css
--ink: #0c0c14;      /* texte courant    */
--ink-soft: #262838; /* texte secondaire */
--accent: #3525a6;   /* liens, boutons   */
--surface: #f6f6fb;  /* tuiles et barres */
```

Chaque paire étant vérifiée en intégration continue, un jeton au contraste insuffisant fait échouer la construction. Les seuils exacts figurent sur la page [Accessibilité](/docs/fr/accessibilite/).
