---
name: "Specification"
short_name: "Specification"
author: "Votre nom"
language: "fr-FR"
locale: "fr_FR"
theme_color: "#22242f"
img_origin: "https://cloudcdn.pro"
form_origin: "https://example.com"
org_type: "Organization"
org_name: "Votre organisation"
org_url: "https://example.com/"
copyright_year: "2026"
licence_note: "Publié sous licence MIT."
tagline: "Une petite bibliothèque, testée de près, qui lit les métadonnées d'un document et renvoie des valeurs typées, avec un outil en ligne de commande pour les scripts et l'intégration continue."
software_name: "yourlib"
software_language: "Rust"
software_runtime: "Rust 1.85 ou version ultérieure"
software_repo: "https://example.com/yourlib"
software_version: "1.0.0"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "Formats"
nav_1_url: "/fr/formats/"
nav_2_label: "Référence"
nav_2_url: "/fr/reference/"
nav_3_label: "Sécurité"
nav_3_url: "/fr/securite/"
nav_4_label: "FAQ"
nav_4_url: "/fr/questions-frequentes/"
nav_cta_label: "Démarrer"
nav_cta_url: "/fr/premiers-pas/"
foot_a_title: "Documentation"
foot_a_1_label: "Premiers pas"
foot_a_1_url: "/fr/premiers-pas/"
foot_a_2_label: "Formats pris en charge"
foot_a_2_url: "/fr/formats/"
foot_a_3_label: "Référence de l'API et des commandes"
foot_a_3_url: "/fr/reference/"
foot_a_4_label: "Questions fréquentes"
foot_a_4_url: "/fr/questions-frequentes/"
foot_b_title: "Projet"
foot_b_1_label: "À propos"
foot_b_1_url: "/fr/a-propos/"
foot_b_2_label: "Notes de version"
foot_b_2_url: "/fr/notes-de-version/"
foot_b_3_label: "Sécurité"
foot_b_3_url: "/fr/securite/"
foot_b_4_label: "Contact"
foot_b_4_url: "/fr/contact/"
foot_c_title: "Informations légales"
foot_c_1_label: "Confidentialité"
foot_c_1_url: "/fr/confidentialite/"
foot_c_2_label: "Flux RSS"
foot_c_2_url: "/rss.xml"
foot_c_3_label: "Plan du site"
foot_c_3_url: "/sitemap.xml"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
en_current: ""
fr_current: " aria-current=\"true\""
home_rel: "fr/"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Navigation principale"
label_theme: "Thème de couleur :"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_breadcrumb: "Fil d'Ariane"
label_home: "Accueil"
label_table: "Tableau"
slug_made_with: "fr/fait-avec-static-site-generator/"
label_search: "Rechercher"
label_search_placeholder: "Rechercher dans la documentation…"
label_search_close: "fermer"
label_search_navigate: "parcourir"
label_search_open: "ouvrir"
label_search_none: "Aucun résultat"
label_search_none_for: "Aucun résultat pour « %q »"
label_search_count_one: "%n résultat trouvé"
label_search_count: "%n résultats trouvés"
label_key_escape: "Échap"
label_key_enter: "Entrée"
label_table_scroll: "Tableau, défilement horizontal"
label_made_with: "Fait avec Static Site Generator"
translation_key: "getting-started"
title: "Premiers pas : installer Specification et lire un document"
description: "Installez Specification, lisez un premier document, fixez des limites pour les fichiers non fiables et essayez l'outil en ligne de commande."
keywords: "métadonnées de document, en-tête de métadonnées, yaml, toml, json, bibliothèque, ligne de commande"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
banner: "https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp"
banner_alt: "Documentation de Specification"
eyebrow: "Guide"
headline: "Premiers pas avec Specification"
lead: "Installez la bibliothèque, lisez un document et fixez vos limites en quelques minutes."
category: "Documentation"
changefreq: "monthly"
priority: "0.9"
schema_type: "WebPage"
---

Specification lit le bloc de métadonnées placé en tête d'un document. Ce guide vous montre comment l'ajouter à un projet, essayer l'outil en ligne de commande et fixer des limites pour les fichiers dont vous n'êtes pas l'auteur.

<div class="install-grid">
<div class="install-card">
<div class="install-card-header"><h2 class="install-card-title">Bibliothèque</h2><span class="install-card-tag">v1.0</span></div>
<p class="install-card-desc">Le découpeur, les trois analyseurs et le générateur de balises meta.</p>
<pre><code>pkg add yourlib</code></pre>
</div>
<div class="install-card">
<div class="install-card-header"><h2 class="install-card-title">Outil en ligne de commande</h2><span class="install-card-tag">Facultatif</span></div>
<p class="install-card-desc">Lisez les métadonnées de vos fichiers dans les scripts et l'intégration continue.</p>
<pre><code>pkg install yourlib-cli</code></pre>
</div>
</div>

<div class="step-item">
<div class="step-header"><span class="step-badge">01</span><h2 class="step-title">Lire un document</h2></div>
<p>Un seul appel sépare l'en-tête du corps et l'analyse :</p>
<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">exemple : lire un document</span>
</div>
<div class="terminal-body">
<div class="t-line"><span class="t-key">let</span> doc = <span class="t-val">&quot;---\ntitle: Bonjour\n---\n# Corps&quot;</span>;</div>
<div class="t-line"><span class="t-key">let</span> (meta, body) = yourlib::split(doc)?;</div>
<div class="t-line">assert_eq!(meta.get(<span class="t-val">&quot;title&quot;</span>), Some(<span class="t-val">&quot;Bonjour&quot;</span>));</div>
</div>
</div>
</div>

<div class="step-item">
<div class="step-header"><span class="step-badge">02</span><h2 class="step-title">Fixer des limites pour les fichiers non fiables</h2></div>
<p>Plafonnez la profondeur d'imbrication et le nombre de clés avant d'analyser un fichier écrit par quelqu'un d'autre :</p>
<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">exemple : analyser avec des limites</span>
</div>
<div class="terminal-body">
<div class="t-line"><span class="t-key">let</span> options = Options { max_depth: <span class="t-val">8</span>, max_keys: <span class="t-val">64</span> };</div>
<div class="t-line"><span class="t-key">let</span> meta = yourlib::parse_with(header, options)?;</div>
</div>
</div>
</div>

<div class="step-item">
<div class="step-header"><span class="step-badge">03</span><h2 class="step-title">Utiliser l'outil en ligne de commande</h2></div>
<p>Affichez les métadonnées d'un fichier en JSON, ou écrivez-les dans un autre format :</p>
<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">terminal : yourlib</span>
</div>
<div class="terminal-body">
<div class="t-line"><span class="t-prompt">$</span>yourlib read article.md --format json</div>
<div class="t-line"><span class="t-prompt">$</span>yourlib read article.md --format yaml --output meta.yaml</div>
</div>
</div>
</div>

<div class="doc-visual-card">
<picture>
<source media="(max-width: 40rem)" srcset="https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-320.webp 320w, https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-640.webp 640w, https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-1200.webp 1200w" sizes="100vw">
<img src="https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-1200.webp" srcset="https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-640.webp 640w, https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-1200.webp 1200w, https://cloudcdn.pro/stocks/images/niketh-vellanki-vJqSAasmCEY-1920.webp 1920w" sizes="(max-width: 40rem) 100vw, 80rem" width="1200" height="675" alt="Une main qui écrit au pinceau et à l’encre noire sur du papier blanc" loading="lazy" decoding="async">
</picture>
<div class="doc-visual-caption">Chaque analyse s'exécute en mémoire locale, sans accès au réseau ni état global.</div>
</div>
