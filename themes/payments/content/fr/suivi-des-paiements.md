---
title: "Suivi des paiements par UETR | Payments"
description: "Comment Payments suit un paiement de bout en bout : un UETR, des codes de statut ISO 20022 en clair, des webhooks signés et des relevés rapprochables."
layout: "hub"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "fr-FR"
locale: "fr_FR"
hreflang: "fr"
translation_key: "tracking"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, infrastructure de paiement, suivi des paiements, exemple"
url: "https://example.com/payments/fr/suivi-des-paiements/"
permalink: "https://example.com/fr/suivi-des-paiements/"
id: "https://example.com/fr/suivi-des-paiements/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Strates bleues abstraites, la carte sociale d’exemple du thème Payments."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Strates bleues abstraites, la carte sociale d’exemple du thème Payments."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Strates bleues abstraites, la carte sociale d’exemple du thème Payments."
twitter_title: "Suivi des paiements par UETR | Payments"
twitter_description: "Comment Payments suit un paiement de bout en bout : un UETR, des codes de statut ISO 20022 en clair, des webhooks signés et des relevés rapprochables."
twitter_url: "https://example.com/fr/suivi-des-paiements/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#101318"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Suivi des paiements par UETR | Payments"
item_description: "Comment Payments suit un paiement de bout en bout : un UETR, des codes de statut ISO 20022 en clair, des webhooks signés et des relevés rapprochables."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Suivi des paiements"
subtitle: "Une référence unique suit le paiement à travers chaque banque traversée : donneur d’ordre et bénéficiaire voient le même historique."
excerpt: "Comment Payments suit un paiement de bout en bout : un UETR, des codes de statut ISO 20022 en clair, des webhooks signés et des relevés rapprochables."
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
headline: "Savoir où en est chaque paiement."
crumb: "Suivi des paiements"
parent_url: "/fr/solutions/"
parent_label: "Solutions"
hero_cta_url: "/fr/developpeurs/"
hero_cta_label: "Suivre par API"
hero_cta2_url: "/fr/contact/#treasury"
hero_cta2_label: "Contacter l’équipe trésorerie"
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

<section class="section" aria-labelledby="trk-ui">
<div class="container split split-flip">
<div class="stack-l">
<p class="eyebrow">Une seule référence</p>
<h2 id="trk-ui">L’UETR suit les fonds.</h2>
<p>Chaque paiement reçoit dès sa création une référence de bout en bout unique (UETR), sous forme d’UUID. Chaque banque du parcours rend compte sur cette référence : le donneur d’ordre, le bénéficiaire et les deux banques voient le même historique.</p>
<p>Les statuts arrivent sous forme de comptes rendus <code>pacs.002</code> et, côté bénéficiaire, d’un avis de crédit <code>camt.054</code>. Le suivi de paiement les transforme en la chronologie ci-dessous.</p>
<a class="text-link" href="/fr/normes/">Les messages sous-jacents <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg></a>
</div>
<figure class="tracker" aria-labelledby="trk-cap">
<div class="tracker-head"><p class="tracker-title" id="trk-cap"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20.5C12 20.5 18.5 14.6 18.5 9.5A6.5 6.5 0 0 0 5.5 9.5C5.5 14.6 12 20.5 12 20.5Z"/><path d="M9.75 9.5A2.25 2.25 0 1 0 14.25 9.5A2.25 2.25 0 1 0 9.75 9.5Z"/></svg> UETR 3d1f7a52-…-9c04</p><span class="badge badge-warn">Exemple : en cours</span></div>
<div class="tracker-amount"><strong>18 400,00 USD</strong><p class="fine"><span>Example Foods SA, Lyon</span> <svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5L19.5 12.5"/><path d="M16 16L19.5 12.5L16 9"/></svg> <span>Example Growers, Mombasa</span></p></div>
<ol class="tracker-steps">
<li class="tracker-step"><span class="tracker-dot"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 12A8.5 8.5 0 1 0 20.5 12A8.5 8.5 0 1 0 3.5 12Z"/><path d="M8.2 12.3L10.8 14.8L15.8 9.5"/></svg></span><span class="tracker-step-body"><strong>Accepté par la banque du donneur d’ordre</strong><span>ACSP : règlement en cours</span></span><time datetime="2026-12-14T10:02:11Z">10:02</time></li>
<li class="tracker-step"><span class="tracker-dot"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 12A8.5 8.5 0 1 0 20.5 12A8.5 8.5 0 1 0 3.5 12Z"/><path d="M8.2 12.3L10.8 14.8L15.8 9.5"/></svg></span><span class="tracker-step-body"><strong>Transmis à l’intermédiaire</strong><span>Frais de 15,00 USD prélevés et consignés</span></span><time datetime="2026-12-14T10:05:40Z">10:05</time></li>
<li class="tracker-step"><span class="tracker-dot"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12C4.5 16.42 8.08 20 12.5 20C16.92 20 20.5 16.42 20.5 12C20.5 7.58 16.92 4 12.5 4C8.08 4 4.5 7.58 4.5 12Z"/><path d="M12.5 7.5L12.5 12L15.5 14"/></svg></span><span class="tracker-step-body"><strong>En attente de la banque du bénéficiaire</strong><span>PDNG : heure limite locale à 14 h EAT</span></span><time datetime="2026-12-14T10:06:02Z">10:06</time></li>
</ol>
<figcaption class="tracker-foot"><span>Crédit prévu <strong>aujourd’hui</strong></span><span class="badge">En attente</span></figcaption>
</figure>
</div>
</section>
<section class="section section-soft" aria-labelledby="codes-heading">
<div class="container">
<div class="section-head">
<p class="eyebrow">Statuts</p>
<h2 id="codes-heading">Six codes disent où en est un paiement.</h2>
<p>Le suivi de paiement traduit les codes de statut ISO 20022 en clair et conserve le code à côté pour vos systèmes.</p>
</div>
<div class="table-responsive">
<table class="data-table">
<caption>Codes de statut de transaction ISO 20022, tels que les affiche le suivi de paiement</caption>
<thead><tr><th scope="col">Code</th><th scope="col">Affiché comme</th><th scope="col">Ce que cela signifie pour vous</th></tr></thead>
<tbody>
<tr><th scope="row"><code>ACTC</code></th><td>Contrôlé</td><td>L’ordre a passé les contrôles techniques et syntaxiques.</td></tr>
<tr><th scope="row"><code>ACSP</code></th><td>En cours</td><td>Accepté ; le règlement est en cours.</td></tr>
<tr><th scope="row"><code>PDNG</code></th><td>En attente</td><td>En attente d’une banque, d’une heure limite ou d’un contrôle. Le motif est affiché.</td></tr>
<tr><th scope="row"><code>ACSC</code></th><td>Réglé</td><td>Le côté donneur d’ordre a réglé.</td></tr>
<tr><th scope="row"><code>ACCC</code></th><td>Crédité</td><td>Les fonds sont sur le compte du bénéficiaire.</td></tr>
<tr><th scope="row"><code>RJCT</code></th><td>Rejeté</td><td>Arrêté, avec le code motif et la règle enfreinte.</td></tr>
</tbody>
</table>
</div>
</div>
</section>
<section class="section" aria-labelledby="trk-how">
<div class="container">
<div class="section-head">
<p class="eyebrow">Mode d’emploi</p>
<h2 id="trk-how">Trois façons de consulter un statut.</h2>
</div>
<ol class="steps">
<li><h3>Dans le portail</h3><p>Recherchez par UETR, montant ou référence de bout en bout et consultez la chronologie ci-dessus.</p></li>
<li><h3>Par webhook</h3><p>Recevez chaque statut sous forme d’événement signé dès qu’une banque le communique.</p></li>
<li><h3>Dans vos relevés</h3><p>Le relevé <code>camt.053</code> reprend l’UETR, ce qui vous permet de pointer chaque paiement sur cette référence.</p></li>
</ol>
</div>
</section>
<section class="section band" aria-labelledby="trk-dev">
<div class="container split split-flip split-centre">
<div class="stack-l">
<p class="eyebrow">Pour les développeurs</p>
<h2 id="trk-dev">Abonnez-vous une fois, suivez chaque étape.</h2>
<p>Chaque événement porte l’UETR, le code de statut, la banque qui le déclare et les frais éventuels. Le réseau le signe, pour que vous puissiez vérifier sa provenance.</p>
<a class="btn btn-primary" href="/fr/developpeurs/">Espace développeurs</a>
</div>
<figure class="code-window">
<div class="code-bar"><figcaption class="fine">Exemple d’événement webhook</figcaption></div>
<pre tabindex="0"><code>{
  <span class="tok-p">"type"</span>: <span class="tok-s">"payment.status"</span>,
  <span class="tok-p">"uetr"</span>: <span class="tok-s">"eb6305c9-1f7f-49de-aed0-16487c27b42d"</span>,
  <span class="tok-p">"status"</span>: <span class="tok-s">"ACCC"</span>,
  <span class="tok-p">"reported_by"</span>: <span class="tok-s">"EXMPGB2LXXX"</span>,
  <span class="tok-p">"charges"</span>: [],
  <span class="tok-p">"at"</span>: <span class="tok-s">"2026-12-14T09:18:14Z"</span>
}</code></pre>
</figure>
</div>
</section>
<section class="faq section" aria-labelledby="trk-faq">
<div class="container">
<div class="section-head"><p class="eyebrow">Questions</p><h2 id="trk-faq" class="faq-title">Le suivi, en questions.</h2></div>
<div class="faq-list">
<details class="faq-item"><summary>Les deux banques doivent-elles être sur le réseau ?</summary><div class="faq-answer"><p>Non. Nous suivons un paiement jusqu’à la dernière banque qui rend compte. La chronologie indique clairement où s’arrête le suivi.</p></div></details>
<details class="faq-item"><summary>Le bénéficiaire peut-il voir le statut ?</summary><div class="faq-answer"><p>Oui, grâce à l’UETR. Le donneur d’ordre peut le lui communiquer, et la banque du bénéficiaire le voit dans l’avis de crédit.</p></div></details>
<details class="faq-item"><summary>Les données de suivi sont-elles conservées ?</summary><div class="faq-answer"><p>Nous gardons l’historique des statuts le temps prévu par votre contrat, puis nous l’effaçons. La politique de confidentialité précise ce qu’un site réel conserve et pendant combien de temps.</p></div></details>
</div>
</div>
</section>
