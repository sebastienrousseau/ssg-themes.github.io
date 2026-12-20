---
layout: "page"
title: "Notes de version et historique des changements | Ondine"
description: "Toutes les versions de Ondine, l’éditeur de code IA d’exemple, de la plus récente à la plus ancienne : ajouts, changements et corrections, datés au format ISO."
keywords: "notes de version ondine, historique des changements, mises à jour éditeur ia"
date: "2026-12-12"
translation_key: "changelog"
breadcrumb_name: "Nouveautés"
headline: "Notes de version"
lead: "Toutes les versions de Ondine, de la plus récente à la plus ancienne. Le format suit Keep a Changelog."
form_origin: "https://example.com"
author: "SSG Theme Suite"
name: "Ondine"
language: "fr-FR"
app_version: "2.4.0"
app_category: "Éditeur de code IA"
app_summary: "Ondine est un éditeur de code IA fictif pour macOS, Windows et Linux qui planifie, modifie et teste le code avec vous. Contenu d’exemple du thème IDE."
price_currency: "EUR"
logo_alt: "Logo de Ondine"
lang_code: "FR"
lang_change: "Changer de langue"
label_theme: "Changer le thème de couleur"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
locale_path: "/ide/fr/"
base_path: "/ide/"
en_current: ""
fr_current: " aria-current=\"true\""
locale_suffix: "fr/"
slug_docs: "documentation"
slug_changelog: "notes-de-version"
label_home: "Accueil Ondine"
label_menu: "Menu"
label_menu_toggle: "Ouvrir ou fermer le menu de navigation"
label_nav: "Navigation principale"
label_langs: "Langue"
label_skip: "Aller au contenu principal"
label_breadcrumb: "Fil d’Ariane"
nav_product: "Produit"
nav_docs: "Documentation"
nav_pricing: "Tarifs"
nav_changelog: "Nouveautés"
cta_download: "Télécharger"
cta_docs: "Lire la documentation"
label_col_product: "Produit"
label_col_resources: "Ressources"
label_col_legal: "Mentions légales"
link_models: "Choisir un modèle"
link_shortcuts: "Raccourcis clavier"
link_faq: "Questions et réponses"
link_privacy: "Confidentialité"
link_security: "Données et sécurité"
link_licence: "Licence du thème (MIT)"
footer_desc: "Un éditeur de code IA pour macOS, Windows et Linux qui planifie, modifie et teste avec vous."
footer_note: "Ondine est un produit fictif présenté par le thème IDE. Ses tarifs, versions, téléchargements et politiques sont du contenu d’exemple."
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

<p>Les dates suivent la norme ISO 8601. Les numéros de version suivent le <a href="https://semver.org/lang/fr/">versionnage sémantique</a> et la présentation suit <a href="https://keepachangelog.com/fr/1.1.0/">Keep a Changelog</a>.</p>

<h2 id="v2-4-0">2.4.0 (2026-12-12)</h2>

<h3>Ajouts</h3>
<ul>
<li>Agents en parallèle : jusqu’à quatre à la fois, chacun dans son propre worktree Git.</li>
<li>Les plans listent les fichiers touchés par chaque étape avant votre validation.</li>
</ul>

<h3>Changements</h3>
<ul>
<li>La sortie des tests s’affiche dans le volet de l’agent au fil de l’exécution, et non plus à la fin.</li>
</ul>

<h3>Corrections</h3>
<ul>
<li>Refuser le dernier bloc d’un fichier ne le laisse plus marqué comme modifié.</li>
</ul>

<h2 id="v2-3-1">2.3.1 (2026-11-20)</h2>

<h3>Corrections</h3>
<ul>
<li>Les complétions ne se figent plus après la reconstruction de l’index du projet.</li>
<li>Le programme d’installation Windows conserve vos réglages lors d’une mise à jour.</li>
</ul>

<h2 id="v2-3-0">2.3.0 (2026-10-30)</h2>

<h3>Ajouts</h3>
<ul>
<li>Des serveurs Model Context Protocol peuvent être ajoutés projet par projet.</li>
<li>Import des réglages de VS Code au premier lancement.</li>
</ul>

<h3>Changements</h3>
<ul>
<li>Chaque tâche (planifier, écrire, relire) peut désormais utiliser un modèle différent.</li>
</ul>
