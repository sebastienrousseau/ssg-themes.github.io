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
title: "Guide d'installation | thème Docs pour SSG"
description: "Installez le thème de documentation Docs pour Static Site Generator : copiez le dossier, réglez trois chemins et construisez en une commande."
keywords: "installer thème docs, mise en place thème de documentation ssg"
translation_key: "install"
headline: "Installer le thème Docs"
lead: "Copiez le thème dans votre site, indiquez sa configuration au générateur, puis construisez. Aucun paquet à installer, aucune étape de compilation propre au thème."
toc_1: "Prérequis"
toc_1_id: "prerequis"
toc_2: "Ajouter le thème"
toc_2_id: "ajouter-le-theme"
toc_3: "Construire le site"
toc_3_id: "construire-le-site"
cur_install: " aria-current=\"page\""
cur_config: ""
cur_ref: ""
cur_a11y: ""
cur_changes: ""
prev_href: "/docs/fr/"
prev_label: "Accueil"
next_href: "/docs/fr/configuration/"
next_label: "Configuration"
layout: "doc"
crumb: "Installation"
edit_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/themes/docs/content/fr/installation.md"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

## Prérequis

Le thème nécessite le binaire `ssg`, version 0.0.56 ou plus récente, et rien d'autre. Aucune chaîne d'outils Node, aucun bundler, aucune étape de gestionnaire de paquets : le thème se compose de Markdown, de gabarits HTML et d'une feuille de style.

```bash
ssg --version
```

## Ajouter le thème

Copiez le répertoire `docs` dans le répertoire `themes/` de votre site :

<div class="tabs" data-tabs>
<div class="tab-panel">
<p class="tab-label">Linux et macOS</p>

```bash
cp -r themes/docs /chemin/vers/votre-site/themes/
```

</div>
<div class="tab-panel">
<p class="tab-label">Windows</p>

```powershell
Copy-Item -Recurse themes\docs C:\chemin\vers\votre-site\themes\
```

</div>
</div>

Le thème apporte son propre `ssg.toml`. Trois clés suffisent à l'adapter :

| Clé | Rôle |
| --- | --- |
| `content_dir` | L'emplacement de votre Markdown |
| `template_dir` | Le répertoire `_layouts` du thème |
| `output_dir` | L'emplacement du site construit |

## Construire le site

Lancez le générateur avec la configuration du thème :

```bash
ssg build -f themes/docs/ssg.toml
```

<div class="callout callout-note" role="note">
<p><strong class="callout-h">Remarque</strong> Le résultat est un site statique complet, sans runtime ni exigence côté serveur. Sa lecture ne demande aucun JavaScript ; les scripts ajoutent la recherche, les onglets de code, les boutons de copie et le choix du thème de couleur.</p>
</div>

Poursuivez avec la [configuration](/docs/fr/configuration/) pour régler vos libellés et vos langues.
