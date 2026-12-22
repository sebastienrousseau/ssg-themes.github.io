---
title: "Payments pour les développeurs : API et outils"
description: "Développez sur le réseau d’exemple Payments : une API REST à clés d’idempotence, des webhooks de statut signés et des outils open source de prévalidation."
layout: "hub"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "fr-FR"
locale: "fr_FR"
hreflang: "fr"
translation_key: "developers"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, infrastructure de paiement, suivi des paiements, exemple"
url: "https://example.com/payments/fr/developpeurs/"
permalink: "https://example.com/fr/developpeurs/"
id: "https://example.com/fr/developpeurs/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Couches bleues abstraites, la carte sociale d’exemple du thème Payments."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Couches bleues abstraites, la carte sociale d’exemple du thème Payments."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Couches bleues abstraites, la carte sociale d’exemple du thème Payments."
twitter_title: "Payments pour les développeurs : API et outils"
twitter_description: "Développez sur le réseau d’exemple Payments : une API REST à clés d’idempotence, des webhooks de statut signés et des outils open source de prévalidation."
twitter_url: "https://example.com/fr/developpeurs/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#101318"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Payments pour les développeurs : API et outils"
item_description: "Développez sur le réseau d’exemple Payments : une API REST à clés d’idempotence, des webhooks de statut signés et des outils open source de prévalidation."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Développeurs"
subtitle: "Émettez un paiement en un seul appel, suivez-le par webhook et contrôlez chaque fichier avant qu’il ne quitte vos systèmes."
excerpt: "Développez sur le réseau d’exemple Payments : une API REST à clés d’idempotence, des webhooks de statut signés et des outils open source de prévalidation."
last_reviewed: "2026-01-15"
news_publication_date: "2026-01-15"
brand_name: "Payments"
brand_url: "https://example.com/"
og_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
og_image_width: "1200"
og_image_height: "742"
storage_prefix: "payments"
form_origin: "https://example.com"
footer_note: "Payments est une marque d’exemple. Contenu d’exemple sous licence MIT : remplacez-le par le vôtre."
headline: "Développez sur le réseau."
crumb: "Développeurs"
hero_cta_url: "/fr/documentation/"
hero_cta_label: "Consulter la référence"
hero_cta2_url: "/fr/essayer/"
hero_cta2_label: "Ouvrir le bac à sable"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
en_current: ''
fr_current: ' aria-current="true"'
last_reviewed_label: "15 janvier 2026"
lang_fr: "true"
label_skip: "Aller au contenu principal"
label_home: "Accueil"
label_breadcrumb: "Fil d’Ariane"
label_reviewed: "Dernière relecture le"
label_save: "Enregistrer la page"
home_path: "/fr/"
crumb_home_url: "https://example.com/fr/"
label_made_with: "Fait avec Static Site Generator"
slug_made_with: "fr/fait-avec-static-site-generator/"
---

<section class="section" aria-labelledby="dev-start">
<div class="container">
<div class="section-head">
<p class="eyebrow">Démarrage rapide</p>
<h2 id="dev-start">De la clé au paiement suivi, en quatre étapes.</h2>
</div>
<ol class="steps">
<li><h3>Obtenez une clé de bac à sable</h3><p>Délivrée le jour même, limitée à des banques de test de part et d’autre.</p></li>
<li><h3>Contrôlez vos données</h3><p>Lancez les outils open source sur un fichier d’exemple pour voir ce qu’une banque rejetterait.</p></li>
<li><h3>Émettez un paiement</h3><p>Un seul <code>POST /v1/payments</code>, avec une clé d’idempotence.</p></li>
<li><h3>Recevez les statuts</h3><p>Abonnez-vous aux webhooks signés et suivez l’UETR.</p></li>
</ol>
</div>
</section>
<section class="section band" aria-labelledby="dev-code">
<div class="container split split-flip split-centre">
<div class="stack-l">
<p class="eyebrow">Outils</p>
<h2 id="dev-code">Contrôlez avant d’envoyer.</h2>
<p>La bibliothèque de validation est open source. Elle lit les formats CSV, Excel, JSON, Parquet et MT101, et produit un <code>pain.001</code>. Elle le contrôle ensuite avec le schéma XSD officiel et les règles du schéma de paiement de votre choix.</p>
<div class="cta-row"><a class="btn btn-primary" href="/fr/installation/">Installer les outils</a><a class="btn btn-secondary" href="/fr/essayer/">Essayer dans le navigateur</a></div>
</div>
<figure class="code-window" data-copy-group>
<div class="code-bar"><figcaption class="fine">Python</figcaption><button class="btn btn-secondary code-copy" type="button" data-copy="dev-snippet" data-label-copied="Copié">Copier</button></div>
<pre tabindex="0"><code id="dev-snippet"><span class="tok-k">from</span> payments <span class="tok-k">import</span> validate_scheme
<span class="tok-c"># rows: your payment records</span>
result = validate_scheme(rows, profile=<span class="tok-s">"sepa-sct"</span>)
<span class="tok-k">for</span> finding <span class="tok-k">in</span> result.violations:
    print(finding.index, finding.rule, finding.message)</code></pre>
<p class="visually-hidden" aria-live="polite" data-copy-status></p>
</figure>
</div>
</section>
<section class="section" aria-labelledby="dev-tools">
<div class="container">
<div class="section-head">
<p class="eyebrow">Intégrations</p>
<h2 id="dev-tools">Là où vous travaillez déjà.</h2>
</div>
<ul class="bento">
<li class="tile tile-wide"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M9.5 6L3.8 12L9.5 18"/><path d="M14.5 6L20.2 12L14.5 18"/></svg></span><h3>Référence de l’API et de la ligne de commande</h3><p>Chaque point de terminaison, commande, option et code de sortie, ainsi que la structure d’un constat.</p><a class="text-link" href="/fr/documentation/">Ouvrir la référence <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg></a></li>
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5.5 8.5L10.5 12.5L5.5 16.5"/><path d="M12.5 16.5L18.5 16.5"/></svg></span><h3>Ligne de commande</h3><p>Validez en intégration continue : un code de sortie non nul fait échouer la tâche.</p><a class="text-link" href="/fr/installation/">Installation <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg></a></li>
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5.5 11L9 14.25L5.5 17.5"/><path d="M11.5 17.5L15.5 17.5"/><g fill="currentColor" stroke="none"><path d="M17.6 9C17.6 9.5 18 9.9 18.5 9.9C19 9.9 19.4 9.5 19.4 9C19.4 8.5 19 8.1 18.5 8.1C18 8.1 17.6 8.5 17.6 9Z"/></g></svg></span><h3>payments-mcp</h3><p>Des outils de paiement en lecture seule pour les agents d’IA, chaque modification étant approuvée par une personne.</p><a class="text-link" href="/fr/serveur-mcp/">Serveur MCP <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg></a></li>
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 10.5A5.5 5.5 0 1 0 16 10.5A5.5 5.5 0 1 0 5 10.5Z"/><path d="M14.6 14.6L19 19"/></svg></span><h3>payments-lsp</h3><p>Les constats dans votre éditeur, au fil de la saisie.</p><a class="text-link" href="/fr/serveur-lsp/">Serveur de langage <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg></a></li>
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12.5 3.5L12.5 14.5"/><path d="M8.77 11L12.5 14.5L15.77 11"/><path d="M4.5 13.5L4.5 18.5C4.5 19.6 5.46 20.5 6.63 20.5L17.63 20.5C18.66 20.5 19.5 19.6 19.5 18.5L19.5 13.5"/></svg></span><h3>Corpus d’exemples</h3><p>Des données d’entrée et le XML attendu pour chacune, pour vos propres tests.</p><a class="text-link" href="/fr/corpus-d-exemples/">Corpus d’exemples <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg></a></li>
</ul>
</div>
</section>
<section class="section section-soft" aria-labelledby="dev-req">
<div class="container split">
<div class="stack">
<p class="eyebrow">Prérequis</p>
<h2 id="dev-req">Ce dont vous avez besoin.</h2>
<p>Les outils nécessitent un environnement Python pris en charge et environ 50 Mo d’espace disque ; une fois installés, ils fonctionnent hors ligne. L’API requiert HTTPS et une clé ; le bac à sable ne demande rien de plus.</p>
</div>
<dl class="stats">
<div class="stat"><dt>Licence des outils</dt><dd>MIT</dd></div>
<div class="stat"><dt>Accès réseau à l’exécution</dt><dd>Aucun</dd></div>
</dl>
</div>
</section>
