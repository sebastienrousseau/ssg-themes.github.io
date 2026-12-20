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
translation_key: "index"
title: "Specification : documenter une bibliothèque de métadonnées"
description: "Présentez des en-têtes de métadonnées structurés et des valeurs typées, avec des exemples d'intégration pour les développeurs de chaînes de publication."
keywords: "métadonnées de document, en-tête de métadonnées, yaml, toml, json, bibliothèque, ligne de commande"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "index"
banner: "https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp"
banner_alt: "Documentation de Specification"
eyebrow: "Bibliothèque de métadonnées de documents"
headline: "Des métadonnées en entrée, des valeurs typées en sortie."
lead: "Lisez les en-têtes YAML, TOML et JSON en une seule passe, avec des limites pour les fichiers non fiables."
category: "Documentation"
changefreq: "monthly"
priority: "1.0"
schema_type: "SoftwareSourceCode"
---

<section class="visage-intro" aria-labelledby="hero-heading">
<div class="wrap">
<p class="lilac-label">Bibliothèque de métadonnées · v1.0 · Code source ouvert</p>
<h1 id="hero-heading">Des métadonnées en entrée, <em>des valeurs typées en sortie.</em></h1>
<p>Specification lit le bloc YAML, TOML ou JSON placé en tête d'un document, le confronte aux limites que vous fixez, puis renvoie des valeurs typées et le corps intact. Elle est livrée sous forme de bibliothèque, accompagnée d'un petit outil en ligne de commande.</p>
<div class="actions">
<a class="primary" href="/fr/premiers-pas/">Installer la bibliothèque</a>
<a href="/fr/formats/">Voir les formats</a>
</div>
<ul class="hero-assurances">
<li>YAML, TOML et JSON</li>
<li>Aucune copie du corps</li>
<li>Des limites pour les entrées non fiables</li>
</ul>
</div>
</section>

<section class="trust-strip" aria-label="Ce que garantit la bibliothèque">
<div class="wrap">
<ul>
<li><b>3 formats</b><span>YAML (<code>---</code>), TOML (<code>+++</code>) et JSON (<code>{ }</code>), reconnus à leur délimiteur.</span></li>
<li><b>Corps sans copie</b><span>Le corps du document est renvoyé sous forme de tranche de votre entrée, jamais copié.</span></li>
<li><b>Couverture de tests complète</b><span>Tests unitaires, tests de propriétés et fuzzing à chaque modification.</span></li>
<li><b>Limites d'entrée</b><span>Plafonnez la profondeur d'imbrication et le nombre de clés avant qu'un fichier malveillant ne vous coûte de la mémoire.</span></li>
</ul>
</div>
</section>

<section class="analysis-stage" aria-labelledby="pipelines-heading">
<div class="wrap image-shell">
<picture>
<source media="(max-width: 40rem)" srcset="https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-320.webp 320w, https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-640.webp 640w, https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp 1200w" sizes="100vw">
<img src="https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp" srcset="https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-640.webp 640w, https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1200.webp 1200w, https://cloudcdn.pro/stocks/images/denny-muller-jLjfAWwHdB8-unsplash-1920.webp 1920w" sizes="(max-width: 40rem) 100vw, 80rem" width="1200" height="675" alt="Un ouvrage de référence ouvert sur des tableaux imprimés, posé sur un bureau en bois" loading="lazy" decoding="async">
</picture>
<div class="consultation-card">
<p class="lilac-label">Chaînes de publication</p>
<h2 id="pipelines-heading">Un seul analyseur pour toutes vos sources de contenu</h2>
<p>Remplacez les expressions régulières écrites à la main par une bibliothèque unique et testée. Lisez du Markdown avec l'un des trois formats d'en-tête et obtenez toujours la même table typée.</p>
<a class="primary" href="/fr/reference/">Lire la référence <span aria-hidden="true">↗</span></a>
</div>
</div>
</section>

<section class="visage-features" aria-labelledby="features-heading">
<div class="wrap">
<header class="section-heading">
<p class="lilac-label">Fonctionnement</p>
<h2 id="features-heading">Prévisible sur les fichiers fiables, prudente avec les autres.</h2>
<p>Chaque étape est une fonction distincte : vous ne payez que le travail que vous demandez.</p>
</header>
<div class="three-cells">
<article><span>01</span><h3>Séparer</h3><p>Trouvez le délimiteur des métadonnées en un seul parcours, et récupérez l'en-tête et le corps sous forme de tranches empruntées.</p></article>
<article><span>02</span><h3>Analyser</h3><p>Lisez l'en-tête YAML, TOML ou JSON dans un modèle de valeurs unique, avec les mêmes accesseurs pour les trois formats.</p></article>
<article><span>03</span><h3>Produire</h3><p>Réécrivez les valeurs dans le format de votre choix, ou produisez des balises HTML <code>&lt;meta&gt;</code> échappées.</p></article>
</div>
</div>
</section>

<section class="visage-process" aria-labelledby="process-heading">
<div class="wrap">
<p class="lilac-label">La chaîne de traitement</p>
<h2 id="process-heading">Une seule passe, du document brut à la sortie vérifiée.</h2>
<div class="process-grid">
<article><b>1</b><h3>Découper</h3><p>Retirez l'indicateur d'ordre des octets et séparez l'en-tête du corps, sans copier ni l'un ni l'autre.</p><small>split(&amp;input)</small></article>
<article><b>2</b><h3>Détecter</h3><p>Lisez le délimiteur pour savoir si l'en-tête est en YAML, en TOML ou en JSON.</p><small>detect(&amp;header)</small></article>
<article><b>3</b><h3>Vérifier</h3><p>Analysez l'en-tête dans vos limites de profondeur, de nombre de clés et de champs obligatoires.</p><small>parse(&amp;header, options)</small></article>
<article><b>4</b><h3>Émettre</h3><p>Sérialisez les valeurs, ou produisez les balises meta de l'en-tête d'une page.</p><small>to_meta(&amp;values)</small></article>
</div>
</div>
</section>

<section class="terminal-stage" aria-labelledby="quickstart-heading">
<div class="wrap terminal-grid">
<div>
<p class="lilac-label">Démarrage rapide</p>
<h2 id="quickstart-heading">Ajoutez la bibliothèque ou installez l'outil</h2>
<p>Appelez la bibliothèque depuis votre propre code, ou utilisez l'outil en ligne de commande pour lire les métadonnées dans vos scripts et votre intégration continue.</p>
<div class="actions">
<a class="primary" href="/fr/premiers-pas/">Guide complet →</a>
<a href="/fr/reference/">Référence de l'API et des commandes</a>
</div>
</div>
<div class="terminal-box my-3">
<div class="terminal-bar">
<span class="terminal-dot dot-red"></span>
<span class="terminal-dot dot-yellow"></span>
<span class="terminal-dot dot-green"></span>
<span class="terminal-title">terminal : yourlib 1.0</span>
</div>
<div class="terminal-body">
<div class="t-line"><span class="t-comment"># 1. Ajoutez la bibliothèque, ou installez l'outil</span></div>
<div class="t-line"><span class="t-prompt">$</span>pkg add yourlib</div>
<div class="t-line"><span class="t-prompt">$</span>pkg install yourlib-cli</div>
<div class="t-line">&nbsp;</div>
<div class="t-line"><span class="t-comment"># 2. Lisez les métadonnées d'un document</span></div>
<div class="t-line"><span class="t-key">let</span> (meta, body) = yourlib::split(doc)?;</div>
<div class="t-line">&nbsp;</div>
<div class="t-line"><span class="t-comment"># 3. Affichez-les en JSON</span></div>
<div class="t-line"><span class="t-prompt">$</span>yourlib read article.md --format json</div>
</div>
</div>
</div>
</section>

<section class="privacy-panel" aria-labelledby="security-heading">
<div class="wrap privacy-grid">
<p class="lilac-label">Conçue pour les entrées non fiables</p>
<div>
<h2 id="security-heading">Un travail borné sur chaque fichier.</h2>
<p>Les limites de profondeur et de nombre de clés arrêtent un fichier piégé avant toute allocation, et chaque analyseur tourne sous fuzzing continu.</p>
</div>
<a href="/fr/securite/">Lire les notes de sécurité <span aria-hidden="true">↓</span></a>
</div>
</section>

<section class="faq visage-faq" aria-labelledby="faq-heading">
<div class="wrap">
<p class="lilac-label">Des réponses claires</p>
<h2 id="faq-heading" class="faq-title">Questions fréquentes</h2>
<div class="faq-list">
<details class="faq-item"><summary>Quels formats sait-elle lire ?</summary><div class="faq-answer"><p>Le YAML entre deux délimiteurs <code>---</code>, le TOML entre deux délimiteurs <code>+++</code>, et un objet JSON en tête de fichier. Les trois produisent le même modèle de valeurs.</p></div></details>
<details class="faq-item"><summary>Copie-t-elle le corps du document ?</summary><div class="faq-answer"><p>Non. Le corps est renvoyé sous forme de tranche de votre entrée. Seul l'en-tête est analysé en valeurs possédées.</p></div></details>
<details class="faq-item"><summary>Comment limiter les fichiers non fiables ?</summary><div class="faq-answer"><p>Passez des options fixant une profondeur maximale et un nombre maximal de clés. Un fichier qui dépasse l'une de ces limites renvoie une erreur avant d'être entièrement analysé.</p></div></details>
<details class="faq-item"><summary>L'outil en ligne de commande est-il obligatoire ?</summary><div class="faq-answer"><p>Non. La compilation par défaut ne contient que la bibliothèque ; l'outil est un complément facultatif.</p></div></details>
</div>
</div>
</section>

<section class="visage-closing" aria-labelledby="closing-heading">
<div class="wrap">
<div>
<p class="lilac-label">Démarrer</p>
<h2 id="closing-heading">Les métadonnées sont la première chose que vous lisez.<br><em>Lisez-les toujours de la même façon.</em></h2>
</div>
<div>
<p>Installez la bibliothèque en une minute sous Linux, macOS ou Windows.</p>
<a class="primary" href="/fr/premiers-pas/">Installer Specification</a>
</div>
</div>
</section>
