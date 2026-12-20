---
language: "fr"
lang_code: "FR"
lang_change: "Changer de langue"
locale_path: "/docs/fr/"
base_path: "/docs/"
home_rel: "fr/"
en_current: ""
fr_current: " aria-current=\"true\""
name: "Docs"
short_name: "Docs"
version_label: "v0.1.0"
author: "SSG Theme Suite"
label_version: "Notes de la version 0.1.0"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Principale"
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
label_security: "Sécurité"
label_copy: "Copier"
label_copied: "Copié"
label_copy_page: "Copier la page"
label_copy_page_title: "Copier cette page en Markdown"
label_view_md: "Voir en Markdown"
label_related: "Pages connexes"
label_ask: "Demander à la documentation"
label_search: "Chercher dans la documentation"
search_placeholder: "Chercher ou demander"
find_results: "Sections"
find_answer: "Réponse tirée de la documentation"
find_answer_note: "Citée depuis ces pages, pas générée. Rien ne quitte votre navigateur."
find_sources: "Sources"
find_none: "Aucune section ne correspond. Essayez moins de mots ou d'autres mots."
find_no_answer: "La documentation ne répond pas directement. Les sections les plus proches suivent."
find_count: "{n} sections trouvées"
find_hint: "Entrée pour ouvrir, Échap pour fermer"
find_loading: "Chargement de l'index"
nav_home: "Accueil"
nav_start: "Démarrer"
nav_guides: "Guides"
nav_concepts: "Concepts"
nav_ref: "Référence"
nav_changes: "Notes de version"
grp_start: "Démarrer"
grp_guides: "Guides"
grp_concepts: "Concepts"
grp_api: "Référence de l'API"
grp_sdks: "SDK et bibliothèques"
grp_apps: "Applications"
grp_ref: "Référence"
grp_changes: "Notes de version"
side_install: "Installer le thème"
side_quickstart: "Démarrage rapide de l'API"
side_config: "Configurer le thème"
side_auth: "Authentifier les requêtes"
side_search: "Recherche et réponses"
side_a11y: "Accessibilité"
side_api: "Points de terminaison"
side_sdks: "JavaScript et Python"
side_apps: "Bureau et ligne de commande"
side_ref: "Clés de front matter"
side_changes: "Historique des versions"
footer_note: "Docs est la marque d'exemple de ce thème. L'API, les bibliothèques et les applications documentées sont fictives ; les pages du thème décrivent le vrai thème."
copyright: "© 2026 SSG Theme Suite. Sous licence MIT ou Apache-2.0."
screenshot_alt: "Le thème Docs : une page d'accueil blanche et sereine avec une commande d'installation et des tuiles par sujet, et des pages avec un navigateur de sujets, une colonne de lecture et un sommaire."
issues_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/issues"
licence_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/LICENSE-MIT"
security_href: "https://github.com/sebastienrousseau/ssg-themes.github.io/blob/main/SECURITY.md"
date: "2026-12-20"
date_label: "20 décembre 2026"
label_made_with: "Fait avec Static Site Generator"
slug_made_with: "fait-avec-static-site-generator/"
sample_badge: "Produit fictif"
slug_install: "installation"
slug_quickstart: "demarrage-rapide"
slug_config: "configuration"
slug_auth: "authentification"
slug_search: "recherche"
slug_a11y: "accessibilite"
slug_api: "api"
slug_sdks: "sdk"
slug_apps: "applications"
slug_ref: "reference"
slug_changes: "notes-de-version"
cur_install: ""
cur_quickstart: ""
cur_config: ""
cur_auth: ""
cur_search: ""
cur_a11y: ""
cur_api: ""
cur_sdks: ""
cur_apps: ""
cur_ref: ""
cur_changes: ""
title: "Fait avec Static Site Generator | Docs"
description: "Les parties de la documentation Docs que Static Site Generator compile, de la navigation latérale à llms.txt, et ce que Skeletonic met en page."
keywords: "colophon thème docs, static site generator, skeletonic"
headline: "La chaîne d’outils sous la documentation Docs"
lead: "Une courte référence sur la chaîne d’outils sous cette documentation : ce qui la compile, ce qui la met en forme et où vit chaque projet."
schema: "page"
changefreq: "monthly"
layout: "page"
translation_key: "made-with-static-site-generator"
crumb: "La chaîne d’outils sous la documentation Docs"
md_url: "/docs/fr/fait-avec-static-site-generator.md"
related_1_href: "/docs/fr/installation/"
related_1_label: "Installer le thème"
related_2_href: "/docs/fr/recherche/"
related_2_label: "Recherche et réponses"
related_3_href: "/docs/fr/notes-de-version/"
related_3_label: "Historique des versions"
---

## Étape de construction

| Entrée | Sortie |
| --- | --- |
| Pages Markdown avec en-tête | Un fichier HTML par page, en anglais et en français |
| Gabarits du thème | Navigation latérale, colonne de sommaire, onglets de code |
| Configuration du site | Plan du site, flux et alternatives hreflang |

[Static Site Generator](https://static-site-generator.com/) réalise tout ce tableau en une seule commande
et n’écrit que des fichiers statiques. Signalez un problème ou lisez le code
dans le [dépôt static-site-generator](https://github.com/sebastienrousseau/static-site-generator).

## Feuille de style

Encadrés, blocs de code, tableaux et grille à trois colonnes reposent sur
[Skeletonic](https://skeletonic.com/). Le thème Docs charge d’abord Skeletonic, puis son propre
`styles.css`, si bien qu’un site peut changer l’apparence de Docs sans
toucher à la base.

## À l’exécution

Aucun code serveur. La recherche, « Demander à la documentation », les
boutons de copie et les onglets de code sont de petits scripts servis
depuis la même origine ; l'index de recherche est un fichier statique que
le script du thème écrit à côté des pages. Les pages restent lisibles sans
JavaScript.

Docs est un produit d’exemple. Comparez d’autres mises en page dans la
[galerie des thèmes SSG](https://themes.static-site-generator.com/).
