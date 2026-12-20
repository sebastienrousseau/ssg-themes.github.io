---
layout: "page"
title: "Prise en main : installation, modèles, raccourcis | Ondine"
description: "Installer Ondine, ouvrir un projet, faire une première modification avec l’agent, choisir un modèle par tâche et apprendre les raccourcis. Exemple fictif."
keywords: "documentation ondine, installer un éditeur de code ia, raccourcis clavier"
date: "2026-12-12"
translation_key: "docs"
breadcrumb_name: "Documentation"
headline: "Bien démarrer avec Ondine"
lead: "Installez l’éditeur, ouvrez un projet et faites votre première modification avec l’agent. Comptez une dizaine de minutes."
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

<h2 id="install">Installation</h2>

<p>Téléchargez la version de votre système depuis la <a href="../#download">section Téléchargement</a>, ou installez Ondine depuis un terminal :</p>

<pre><code>curl -fsSL https://example.com/ondine/install.sh | sh</code></pre>

<p>Sous Windows, lancez <code>irm https://example.com/ondine/install.ps1 | iex</code> dans PowerShell. Ondine cherche les mises à jour au démarrage et les installe au redémarrage suivant.</p>

<h2 id="open">Ouvrir un projet</h2>

<p>Choisissez <strong>Fichier › Ouvrir un dossier</strong>, ou lancez <code>ondine .</code> depuis un terminal dans le projet. Ondine indexe le dossier en arrière-plan ; la recherche et les complétions utilisent l’index dès qu’il est prêt.</p>

<h2 id="first-change">Faire une première modification</h2>

<ol>
<li>Appuyez sur <kbd>⌘L</kbd> (<kbd>Ctrl+L</kbd> sous Windows et Linux) pour ouvrir le volet de l’agent.</li>
<li>Décrivez la modification en une phrase, comme à un collègue.</li>
<li>Lisez le plan. Corrigez une étape si besoin, puis validez avec <kbd>⌘↵</kbd>.</li>
<li>Relisez chaque diff. Acceptez un bloc avec <kbd>⌘↵</kbd> ou refusez-le avec <kbd>⌘⌫</kbd>.</li>
<li>Demandez à l’agent de lancer vos tests, ou lancez-les vous-même dans le terminal.</li>
</ol>

<h2 id="models">Choisir un modèle</h2>

<p>Chaque tâche peut avoir son propre modèle. Les modèles locaux passent par Ollama ou tout serveur compatible OpenAI ; les modèles hébergés sont fournis avec Pro ou avec votre propre clé d’API. Réglez-les dans <strong>Réglages › Modèles</strong>, ou dans le fichier de réglages :</p>

<pre><code># ~/.config/ondine/settings.toml
[models]
plan   = "local:coder-14b"
write  = "local:coder-7b"
review = "hosted:default"</code></pre>

<p>Un modèle local demande 16 Go de mémoire. Si une tâche n’a pas de modèle défini, Ondine utilise celui choisi pour l’écriture.</p>

<h2 id="shortcuts">Raccourcis clavier</h2>

<table>
<thead><tr><th scope="col">Action</th><th scope="col">macOS</th><th scope="col">Windows et Linux</th></tr></thead>
<tbody>
<tr><td>Ouvrir le volet de l’agent</td><td><kbd>⌘L</kbd></td><td><kbd>Ctrl+L</kbd></td></tr>
<tr><td>Accepter une suggestion</td><td><kbd>Tab</kbd></td><td><kbd>Tab</kbd></td></tr>
<tr><td>Accepter un bloc</td><td><kbd>⌘↵</kbd></td><td><kbd>Ctrl+Entrée</kbd></td></tr>
<tr><td>Refuser un bloc</td><td><kbd>⌘⌫</kbd></td><td><kbd>Ctrl+Retour arrière</kbd></td></tr>
<tr><td>Ouvrir le terminal</td><td><kbd>⌃`</kbd></td><td><kbd>Ctrl+`</kbd></td></tr>
<tr><td>Palette de commandes</td><td><kbd>⇧⌘P</kbd></td><td><kbd>Ctrl+Maj+P</kbd></td></tr>
</tbody>
</table>

<h2 id="security">Données et sécurité</h2>

<ul>
<li>Les réglages, l’historique et l’index du projet restent dans <code>~/.config/ondine</code> et dans le dossier du projet.</li>
<li>Avec un modèle hébergé, seuls les fichiers et les lignes utiles à l’étape en cours sont envoyés, directement au fournisseur.</li>
<li>Les rapports d’usage sont désactivés par défaut. Activez-les dans <strong>Réglages › Confidentialité</strong>.</li>
<li>Signalez une vulnérabilité à <a href="mailto:security@example.com">security@example.com</a>.</li>
</ul>
