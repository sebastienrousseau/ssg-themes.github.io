---
title: "Vérifier un document dans le navigateur | Document"
description: "Collez un document et vérifiez-le dans votre navigateur avant de le modifier : élément racine et nombre d’éléments, sans rien envoyer à un serveur."
keywords: "bac à sable document, document bien formé, navigateur"
layout: "doc"
language: "fr"
translation_key: "playground"
date: "2026-12-08"
schema: "page"
changefreq: "monthly"
eyebrow: "Interactif"
headline: "Bac à sable de Document"
lead: "Vérifiez qu’un fichier est bien formé avant de le modifier, sans rien téléverser."
prev_href: "/fr/formats/"
prev_label: "Formats"
next_href: "/fr/licence/"
next_label: "Licence"
toc_1: "Essayez dans votre navigateur"
toc_1_id: "try"
toc_2: "Votre propre moteur"
toc_2_id: "engine"
name: "Document"
short_name: "Document"
author: "Mainteneurs de Document"
lang_code: "FR"
lang_change: "Changer de langue"
locale_path: "/fr/"
base_path: "/"
copyright_year: "2026"
img_origin: ""
form_origin: ""
favicon: ""
logo: ""
og_image: ""
og_image_width: ""
og_image_height: ""
og_image_local: "images/screenshot.png"
og_image_alt: "Page d’accueil du thème Document, avec ses onglets de code et son tableau comparatif"
org_type: "Organization"
org_name: "Mainteneurs de Document"
org_url: "https://example.com/"
org_same_as_1: "https://example.com/source/"
org_same_as_2: ""
software_name: "Document"
software_description: "Une bibliothèque d’exemple fictive qui analyse, modifie et réécrit des documents balisés en conservant leur mise en forme, avec un langage de requête, un outil en ligne de commande et une version pour le navigateur."
software_language: "Rust"
software_platforms: "Linux, macOS, Windows, WebAssembly"
software_repo: "https://example.com/source/"
software_licence_url: "https://opensource.org/licenses/MIT"
software_version: "1.0.0"
app_name: "Document CLI"
app_path: "fr/getting-started/"
app_os: "Linux, macOS, Windows"
lang_1_label: "English"
lang_1_code: "en"
lang_1_url: "/"
lang_1_current: ""
lang_2_label: "Français"
lang_2_code: "fr"
lang_2_url: "/fr/"
lang_2_current: " aria-current=\"true\""
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Principal"
label_langs: "Langue"
label_theme: "Thème de couleur"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_docs: "Documentation"
label_footer_nav: "Documentation"
label_docs_nav: "Sections de la documentation"
label_crumbs: "Fil d’Ariane"
label_pager: "Page"
label_prev: "Précédent"
label_next: "Suivant"
label_toc: "Sur cette page"
label_copy_md: "Copier en Markdown"
label_copy_md_title: "Copier cette page en Markdown"
label_copied: "Copié"
label_llms_title: "Index de la documentation pour les agents IA"
llms_url: "/llms.txt"
nav_home: "Accueil"
nav_1_label: "Premiers pas"
nav_1_url: "/fr/getting-started/"
nav_2_label: "Bac à sable"
nav_2_url: "/fr/playground/"
nav_3_label: "Formats"
nav_3_url: "/fr/formats/"
nav_4_label: ""
nav_4_url: ""
side_1_label: "Premiers pas"
side_1_url: "/fr/getting-started/"
side_2_label: "Formats"
side_2_url: "/fr/formats/"
side_3_label: "Bac à sable"
side_3_url: "/fr/playground/"
foot_1_label: "Premiers pas"
foot_1_url: "/fr/getting-started/"
foot_2_label: "Formats"
foot_2_url: "/fr/formats/"
foot_3_label: "Bac à sable"
foot_3_url: "/fr/playground/"
foot_4_label: "Licence"
foot_4_url: "/fr/licence/"
footer_note: "Document est une bibliothèque d’édition fictive qui sert à présenter ce thème. Le contenu d’exemple est publié sous licence MIT."
side_1_cur: ""
side_2_cur: ""
side_3_cur: " aria-current=\"page\""
---

<div class="playground-box" id="doc-playground">
<div class="playground-header">
<div>
<h2 class="playground-title" id="try">Essayez dans votre navigateur</h2>
<p class="field-hint">Tout se passe dans cette page. Rien de ce que vous saisissez ne quitte votre appareil.</p>
</div>
<span id="playground-status" class="status-tag" role="status">Prêt</span>
</div>

<div class="demo-step">
<div class="step-head">
<span class="step-num" aria-hidden="true">1</span>
<h3 class="step-title">Collez un document</h3>
</div>
<div class="playground-field">
<label for="playground-xml">Source du document</label>
<textarea id="playground-xml" class="playground-textarea" spellcheck="false" rows="8">&lt;note&gt;
  &lt;to&gt;Ada&lt;/to&gt;
  &lt;body&gt;Bonjour&lt;/body&gt;
&lt;/note&gt;</textarea>
</div>
<div class="demo-toolbar">
<button type="button" id="btn-check" class="pill pill-primary">Vérifier le document</button>
<button type="button" id="btn-clear" class="pill pill-ghost">Effacer</button>
</div>
</div>

<div class="demo-step">
<div class="step-head">
<span class="step-num" aria-hidden="true">2</span>
<h3 class="step-title">Voir le résultat</h3>
</div>
<div class="playground-stats" role="group" aria-label="Statistiques du document">
<div class="stat-pill">
<span class="stat-label">Élément racine</span>
<span id="stat-root" class="stat-val">—</span>
</div>
<div class="stat-pill">
<span class="stat-label">Éléments</span>
<span id="stat-nodes" class="stat-val">—</span>
</div>
</div>
<pre id="output-view" class="output-view" tabindex="0" role="region" aria-live="polite" aria-label="Résultat">Appuyez sur Vérifier le document pour voir le résultat.</pre>
</div>
</div>

<script type="module" src="/assets/playground.js"></script>

<h2 id="engine">Votre propre moteur</h2>

Document ne modifie que des fichiers bien formés : c’est donc la première vérification à faire sur tout fichier reçu. L’exemple ci-dessus utilise un petit analyseur qui lit l’entrée comme du texte, sans jamais la transformer en balisage. Un site construit sur ce thème branche le même balisage sur son propre moteur, par exemple une version WebAssembly de sa bibliothèque, chargée sur cette seule page pour que le reste du site reste léger.
