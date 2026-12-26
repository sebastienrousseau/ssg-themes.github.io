---
layout: "index"
title: "IDE : thème pour sites d’éditeurs de code IA"
description: "Un site d’éditeur de code IA d’exemple : planifier, écrire, relire, tester et livrer dans une seule fenêtre, avec modèles locaux, tarifs et téléchargements."
keywords: "thème site ide, éditeur de code ia, page produit application développeur"
date: "2026-12-12"
news_publication_date: "2026-12-12"
translation_key: "home"
pill_tag: "Nouveau"
pill_text: "IDE 2.4 : des agents en parallèle dans des worktrees"
headline: "L’éditeur qui montre son travail."
lead: "IDE est un éditeur de code IA qui planifie une modification, édite vos fichiers et lance vos tests, puis attend que vous validiez chaque ligne."
cta_download_mac: "Télécharger pour Mac"
hero_note: "Aussi pour Windows et Linux. Gratuit pour un usage personnel."
ed_explorer: "Explorateur"
ed_accept: "Accepter"
ed_reject: "Refuser"
ed_accept_key: "⌘ Entrée"
ed_reject_key: "⌘ Effacer"
ed_agent: "Agent"
ed_model: "Modèle local"
ed_prompt: "Calcule la TVA par ligne, pas par commande, et garde les tests au vert."
ed_step_1: "Lu checkout.ts et tax.ts"
ed_step_2: "Arrondi déplacé dans lineTotal()"
ed_step_3: "npm test lancé : 14 réussis"
ed_reply: "Deux fichiers modifiés. Le total de la commande correspond désormais à la facture au centime près. Voir le diff ?"
ed_input: "Demandez une modification à IDE…"
ed_tests: "✓ 14 tests réussis"
ed_caption: "L’éditeur IDE : une arborescence de fichiers, checkout.ts avec un diff en ligne qui déplace l’arrondi de la TVA dans une fonction lineTotal, et un volet d’agent qui liste les étapes suivies et une série de tests réussie."
form_origin: "https://example.com"
author: "SSG Theme Suite"
name: "IDE"
language: "fr-FR"
app_version: "2.4.0"
app_category: "Éditeur de code IA"
app_summary: "IDE est un éditeur de code IA fictif pour macOS, Windows et Linux qui planifie, modifie et teste le code avec vous. Contenu d’exemple du thème IDE."
price_currency: "EUR"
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
label_home: "Accueil IDE"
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
footer_note: "IDE est un produit fictif présenté par le thème IDE. Ses tarifs, versions, téléchargements et politiques sont du contenu d’exemple."
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

<section id="product" class="band">
  <div class="wrap">
    <div class="band-head">
      <h2>De la première idée à la pull request.</h2>
      <p>Cinq tâches, une seule fenêtre, dans l’ordre où vous travaillez déjà.</p>
    </div>
    <div class="bento">
      <div class="tile">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/></svg></span>
        <span class="job">Planifier</span>
        <h3>Validez le plan avant toute modification.</h3>
        <p>Décrivez la modification en une phrase. IDE lit le code nécessaire et répond par des étapes numérotées que vous pouvez corriger.</p>
<pre class="well"><code>1  Lire src/checkout.ts et src/tax.ts
2  Déplacer l’arrondi dans lineTotal()
3  Mettre à jour tests/checkout.test.ts
<span class="d">Valider le plan  ⌘↵</span></code></pre>
      </div>
      <div class="tile">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 4l-4 16"/></svg></span>
        <span class="job">Écrire</span>
        <h3>Des suggestions qui connaissent tout le projet.</h3>
        <p>Les complétions s’appuient sur vos types, vos tests et vos dernières modifications, pas seulement sur le fichier ouvert. Tab accepte, Échap ignore.</p>
<pre class="well"><code><span class="k">export function</span> <span class="f">lineTotal</span>(l: <span class="t">Line</span>) {
  <span class="k">return</span> <span class="d">round(l.price * l.qty * (1 + TAX_RATE));</span>
}</code></pre>
      </div>
      <div class="tile tile-sm">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M6 3v12M18 9v12M6 15a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM18 3a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM6 6h6a3 3 0 0 1 3 3"/></svg></span>
        <span class="job">Relire</span>
        <h3>Chaque modification est un diff à valider.</h3>
        <p>Les changements arrivent par blocs que vous acceptez ou refusez. Rien n’est enregistré sans votre accord.</p>
<pre class="well"><code>src/checkout.ts  <span class="add">+6</span> <span class="del">−2</span>
src/tax.ts       <span class="add">+1</span> <span class="del">−1</span></code></pre>
      </div>
      <div class="tile tile-sm">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/></svg></span>
        <span class="job">Tester</span>
        <h3>Les tests passent avant que vous voyiez le résultat.</h3>
        <p>L’agent lance votre commande de test et corrige ce qui échoue, dans la limite que vous fixez.</p>
<pre class="well"><code>$ npm test
<span class="ok">✓ 14 réussis</span> <span class="d">(1,9 s)</span></code></pre>
      </div>
      <div class="tile tile-sm">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M21 3 10 14M21 3l-7 18-4-7-7-4z"/></svg></span>
        <span class="job">Livrer</span>
        <h3>Commitez et ouvrez la pull request.</h3>
        <p>IDE rédige le message de commit à partir du diff et ouvre la pull request avec les résultats des tests.</p>
<pre class="well"><code>$ git commit -m "TVA arrondie par ligne"
<span class="ok">→ Pull request ouverte</span></code></pre>
      </div>
    </div>
  </div>
</section>

<section id="privacy" class="band">
  <div class="wrap">
    <div class="band-head">
      <h2>Votre code reste sur votre machine.</h2>
      <p>Choisissez le modèle de chaque tâche. Les modèles locaux ne quittent jamais votre ordinateur ; les modèles hébergés ne voient que ce que vous envoyez.</p>
    </div>
    <div class="bento bento-3">
      <div class="tile">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="11" rx="2"/><path d="M2 19h20"/></svg></span>
        <h3>Des modèles locaux, hors ligne.</h3>
        <p>Faites tourner des modèles à poids ouverts avec Ollama ou tout serveur compatible OpenAI sur votre propre matériel, réseau coupé.</p>
      </div>
      <div class="tile">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3"/></svg></span>
        <h3>Vos clés, votre facture.</h3>
        <p>Utilisez la clé d’API du fournisseur que vous payez déjà. Les requêtes vont de votre machine à la sienne, sans passer par IDE.</p>
      </div>
      <div class="tile">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/></svg></span>
        <h3>Rien de conservé, rien d’entraîné.</h3>
        <p>IDE ne stocke aucun code sur ses serveurs et n’entraîne aucun modèle avec. Les rapports d’usage restent désactivés tant que vous ne les activez pas.</p>
      </div>
    </div>
  </div>
</section>

<section id="integrations" class="band">
  <div class="wrap">
    <div class="band-head">
      <h2>Compatible avec vos outils actuels.</h2>
      <p>Les standards ouverts d’abord, pour que votre configuration vous suive.</p>
    </div>
    <ul class="chips">
      <li><strong>Git</strong>Branches, worktrees, blame et indexation, intégrés.</li>
      <li><strong>Serveurs de langage</strong>Tout serveur LSP pour les définitions, les renommages et les diagnostics.</li>
      <li><strong>Model Context Protocol</strong>Donnez à l’agent vos propres outils : bases de données, tickets, documentation.</li>
      <li><strong>Dev Containers</strong>Ouvrez un projet devcontainer.json et travaillez à l’intérieur.</li>
      <li><strong>À distance via SSH</strong>Modifiez et exécutez du code sur un serveur comme en local.</li>
      <li><strong>Vos raccourcis</strong>Raccourcis Vim, Emacs ou VS Code, avec import des réglages.</li>
    </ul>
  </div>
</section>

<section id="pricing" class="band">
  <div class="wrap">
    <div class="band-head">
      <h2>Gratuit pour commencer. Pro quand il vous en faut plus.</h2>
      <p>Chaque formule comprend l’éditeur, les modèles locaux et Git. Vous payez les modèles hébergés et les outils d’équipe.</p>
    </div>
    <div class="bento bento-3">
      <div class="tile plan">
        <h3>Gratuit</h3>
        <p class="price">0 € <small>par mois</small></p>
        <p>Pour les projets personnels.</p>
        <ul><li>Usage illimité avec des modèles locaux</li><li>Planifier, écrire, relire et tester</li><li>Forum de la communauté</li></ul>
        <a class="btn btn-secondary" href="#download">Télécharger gratuitement</a>
      </div>
      <div class="tile plan is-featured">
        <h3>Pro</h3>
        <p class="price">19 € <small>par mois</small></p>
        <p>Pour les développeurs professionnels.</p>
        <ul><li>Modèles hébergés, 500 exécutions d’agent par mois</li><li>Agents en parallèle dans des worktrees</li><li>Assistance par e-mail</li></ul>
        <a class="btn btn-primary" href="#download">Essayer 14 jours</a>
      </div>
      <div class="tile plan">
        <h3>Équipe</h3>
        <p class="price">38 € <small>par utilisateur et par mois</small></p>
        <p>Pour les équipes qui partagent un code.</p>
        <ul><li>Règles et prompts partagés</li><li>Authentification unique et journal d’audit</li><li>Une seule facture pour l’équipe</li></ul>
        <a class="btn btn-secondary" href="mailto:sales@example.com">Contacter l’équipe commerciale</a>
      </div>
    </div>
    <p class="fine">Tarifs d’exemple pour un produit fictif.</p>
  </div>
</section>

<section id="download" class="band">
  <div class="wrap">
    <div class="band-head">
      <h2>Téléchargez IDE 2.4.</h2>
      <p>Des versions signées pour chaque système. Aucun compte requis.</p>
    </div>
    <div class="bento bento-3">
      <div class="tile platform">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/></svg></span>
        <h3>macOS</h3>
        <dl><dt>Puce</dt><dd>Apple silicon ou Intel</dd><dt>Requiert</dt><dd>macOS 13 Ventura ou ultérieur</dd><dt>Paquet</dt><dd>.dmg universel</dd></dl>
        <a class="btn btn-primary" href="https://example.com/ide/download/macos">Télécharger pour Mac</a>
      </div>
      <div class="tile platform">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 5l8-1v8H3zM13 3.8 21 3v9h-8zM3 13h8v7l-8-1zM13 13h8v8l-8-1z"/></svg></span>
        <h3>Windows</h3>
        <dl><dt>Puce</dt><dd>x64 ou Arm64</dd><dt>Requiert</dt><dd>Windows 10 (22H2) ou 11</dd><dt>Paquet</dt><dd>programme d’installation .exe</dd></dl>
        <a class="btn btn-primary" href="https://example.com/ide/download/windows">Télécharger pour Windows</a>
      </div>
      <div class="tile platform">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 17l6-6-6-6M12 19h8"/></svg></span>
        <h3>Linux</h3>
        <dl><dt>Puce</dt><dd>x86-64 ou Arm64</dd><dt>Requiert</dt><dd>glibc 2.31 ou ultérieure</dd><dt>Paquet</dt><dd>.deb, .rpm, AppImage</dd></dl>
        <a class="btn btn-primary" href="https://example.com/ide/download/linux">Télécharger pour Linux</a>
      </div>
    </div>
    <div class="cmds" data-copy-label="Copier" data-copied-label="Copié">
      <h3>Ou installez depuis un terminal</h3>
      <div class="cmd" data-cmd="macOS et Linux">
        <p>macOS et Linux</p>
<pre class="well"><code>curl -fsSL https://example.com/ide/install.sh | sh</code></pre>
      </div>
      <div class="cmd" data-cmd="Windows PowerShell">
        <p>Windows PowerShell</p>
<pre class="well"><code>irm https://example.com/ide/install.ps1 | iex</code></pre>
      </div>
      <p class="fine">Chaque système requiert 8 Go de mémoire, ou 16 Go pour les modèles locaux.</p>
    </div>
  </div>
</section>

<section id="release" class="band">
  <div class="wrap">
    <div class="release">
      <div>
        <p class="eyebrow">Dernière version</p>
        <p class="release-version">IDE 2.4</p>
        <p><time datetime="2026-12-12">12 décembre 2026</time></p>
      </div>
      <div>
        <h2>Les nouveautés de la 2.4</h2>
        <ul><li>Jusqu’à quatre agents à la fois, chacun dans son propre worktree Git.</li><li>Les plans indiquent les fichiers touchés par chaque étape avant votre validation.</li><li>La sortie des tests s’affiche dans le volet de l’agent au fil de l’exécution.</li></ul>
        <a class="inline-link" href="notes-de-version/">Lire les notes de version 2.4</a>
      </div>
    </div>
  </div>
</section>

<section class="faq band" id="faq" aria-labelledby="faq-heading">
  <div class="wrap">
    <div class="band-head">
      <h2 id="faq-heading" class="faq-title">Questions et réponses</h2>
    </div>
    <div class="faq-list">
    <details class="faq-item"><summary>IDE est-elle gratuite ?</summary><div class="faq-answer"><p>L’éditeur, les modèles locaux et les fonctions Git sont gratuits pour un usage personnel, sans limite de durée. Pro ajoute les modèles hébergés et les agents en parallèle ; Équipe ajoute les règles partagées, l’authentification unique et un journal d’audit.</p></div></details>
    <details class="faq-item"><summary>Peut-on essayer Pro ?</summary><div class="faq-answer"><p>Oui. Pro est gratuit pendant 14 jours, sans carte bancaire. À la fin de l’essai, IDE repasse à la formule Gratuit sauf si vous vous abonnez.</p></div></details>
    <details class="faq-item"><summary>Mon code quitte-t-il ma machine ?</summary><div class="faq-answer"><p>Pas avec un modèle local. Avec un modèle hébergé, IDE n’envoie que les fichiers et les lignes dont l’agent a besoin pour l’étape en cours, directement au fournisseur choisi.</p></div></details>
    <details class="faq-item"><summary>Quels modèles puis-je utiliser ?</summary><div class="faq-answer"><p>Tout modèle servi par Ollama ou par un point d’accès compatible OpenAI, ainsi que les modèles hébergés inclus dans Pro. Vous pouvez choisir un modèle différent pour planifier, écrire et relire.</p></div></details>
    <details class="faq-item"><summary>Puis-je reprendre mes réglages VS Code ?</summary><div class="faq-answer"><p>Oui. Au premier lancement, IDE propose d’importer vos raccourcis, votre thème de couleurs et vos réglages depuis VS Code. Les extensions ne sont pas importées.</p></div></details>
    <details class="faq-item"><summary>De quoi ai-je besoin pour l’utiliser ?</summary><div class="faq-answer"><p>macOS 13 ou ultérieur, Windows 10 (22H2) ou ultérieur, ou Linux avec glibc 2.31 ou ultérieure, et 8 Go de mémoire. Les modèles locaux demandent 16 Go.</p></div></details>
    </div>
  </div>
</section>

<section class="band closing">
  <div class="wrap-read">
    <h2>Votre prochaine modification commence ici.</h2>
    <p>Téléchargez IDE et confiez-lui la première tâche de votre liste.</p>
    <div class="cta-row">
      <a class="btn btn-primary btn-lg" href="#download">Télécharger pour Mac</a>
      <a class="btn btn-secondary btn-lg" href="documentation/">Lire la documentation</a>
    </div>
  </div>
</section>
