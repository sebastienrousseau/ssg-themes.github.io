---
title: "La norme ISO 20022 expliquée | Payments"
description: "Les familles de messages ISO 20022, les contrôles de qualité des données qui conditionnent le traitement automatisé, et des références pour pain.001."
layout: "hub"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "fr-FR"
locale: "fr_FR"
hreflang: "fr"
translation_key: "standards"
name: "Payments"
short_name: "payments"
keywords: "ISO 20022, infrastructure de paiement, suivi des paiements, exemple"
url: "https://example.com/payments/fr/normes/"
permalink: "https://example.com/fr/normes/"
id: "https://example.com/fr/normes/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Couches bleues abstraites, la carte sociale d’exemple du thème Payments."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Couches bleues abstraites, la carte sociale d’exemple du thème Payments."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Couches bleues abstraites, la carte sociale d’exemple du thème Payments."
twitter_title: "La norme ISO 20022 expliquée | Payments"
twitter_description: "Les familles de messages ISO 20022, les contrôles de qualité des données qui conditionnent le traitement automatisé, et des références pour pain.001."
twitter_url: "https://example.com/fr/normes/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#1a1414"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "La norme ISO 20022 expliquée | Payments"
item_description: "Les familles de messages ISO 20022, les contrôles de qualité des données qui conditionnent le traitement automatisé, et des références pour pain.001."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Normes"
subtitle: "Tous les messages du réseau suivent la norme ISO 20022. Voici le rôle de chaque famille, et ce qui permet un traitement de bout en bout sans intervention."
excerpt: "Les familles de messages ISO 20022, les contrôles de qualité des données qui conditionnent le traitement automatisé, et des références pour pain.001."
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
headline: "ISO 20022, de bout en bout."
crumb: "Normes"
hero_cta_url: "/fr/pain-001/"
hero_cta_label: "Commencer par pain.001"
hero_cta2_url: "/fr/feuille-de-route-iso20022/"
hero_cta2_label: "Feuille de route de migration"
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

<section class="section" aria-labelledby="std-what">
<div class="container split">
<div class="stack-l">
<p class="eyebrow">ISO 20022</p>
<h2 id="std-what">Un langage commun pour la monnaie.</h2>
<p>La norme ISO 20022 est la norme internationale des messages financiers. Elle remplace les champs courts et figés des anciens messages MT par des données structurées : qui paie, qui est payé, où ils se trouvent, et pour quel motif.</p>
<p>C’est cette structure qui permet de filtrer, d’acheminer et de rapprocher un paiement sans intervention humaine. Encore faut-il que les données soient correctement renseignées : c’est pourquoi la qualité des données est désormais le véritable chantier.</p>
</div>
<div class="table-responsive">
<table class="data-table">
<caption>Les familles de messages, avec un exemple pour chacune</caption>
<thead><tr><th scope="col">Famille</th><th scope="col">Rôle</th><th scope="col">Exemple</th></tr></thead>
<tbody>
<tr><th scope="row"><code>pain</code></th><td>Initiation de paiement, du client vers la banque</td><td><code>pain.001</code>, <code>pain.008</code></td></tr>
<tr><th scope="row"><code>pacs</code></th><td>Compensation et règlement, de banque à banque</td><td><code>pacs.008</code>, <code>pacs.002</code></td></tr>
<tr><th scope="row"><code>camt</code></th><td>Gestion de trésorerie, de la banque vers le client</td><td><code>camt.053</code>, <code>camt.054</code></td></tr>
</tbody>
</table>
</div>
</div>
</section>
<section class="section section-soft" aria-labelledby="std-check">
<div class="container">
<div class="section-head">
<p class="eyebrow">Qualité des données</p>
<h2 id="std-check">Trois contrôles avant la prochaine échéance.</h2>
<p>Dans un monde de données structurées, les mêmes trois défauts sont à l’origine de la plupart des rejets. Chacun correspond à une règle contrôlée par les outils.</p>
</div>
<ul class="bento">
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20.5C12 20.5 18.5 14.6 18.5 9.5A6.5 6.5 0 0 0 5.5 9.5C5.5 14.6 12 20.5 12 20.5Z"/><path d="M9.75 9.5A2.25 2.25 0 1 0 14.25 9.5A2.25 2.25 0 1 0 9.75 9.5Z"/></svg></span><h3>Adresses structurées</h3><p>La ville et le pays dans leurs propres champs, et non sur une seule ligne libre.</p></li>
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8.5 8.5C8.5 10.43 10.07 12 12 12C13.93 12 15.5 10.43 15.5 8.5C15.5 6.57 13.93 5 12 5C10.07 5 8.5 6.57 8.5 8.5Z"/><path d="M5.5 19.5C5.5 15.6 8.4 13 12 13C15.6 13 18.5 15.6 18.5 19.5Z"/></svg></span><h3>Identifiants des parties</h3><p>Un identifiant d’entité juridique (LEI) ou un BIC lorsque le schéma l’exige.</p></li>
<li class="tile"><span class="icon" aria-hidden="true"><svg class="g" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6.25 12.5L7.75 12.5C8.16 12.5 8.5 12.86 8.5 13.3L8.5 17.7C8.5 18.14 8.16 18.5 7.75 18.5L6.25 18.5C5.84 18.5 5.5 18.14 5.5 17.7L5.5 13.3C5.5 12.86 5.84 12.5 6.25 12.5Z"/><path d="M11.25 8.5L12.75 8.5C13.16 8.5 13.5 8.86 13.5 9.3L13.5 17.7C13.5 18.14 13.16 18.5 12.75 18.5L11.25 18.5C10.84 18.5 10.5 18.14 10.5 17.7L10.5 9.3C10.5 8.86 10.84 8.5 11.25 8.5Z"/><path d="M16.25 5.5L17.75 5.5C18.16 5.5 18.5 5.81 18.5 6.19L18.5 17.7C18.5 18.14 18.16 18.5 17.75 18.5L16.25 18.5C15.84 18.5 15.5 18.14 15.5 17.7L15.5 6.19C15.5 5.81 15.84 5.5 16.25 5.5Z"/><path d="M4 20.5L20 20.5"/></svg></span><h3>Des totaux cohérents</h3><p>Le nombre de transactions et la somme de contrôle correspondent aux lignes.</p></li>
</ul>
</div>
</section>
<section class="section" aria-labelledby="std-ref">
<div class="container">
<div class="section-head">
<p class="eyebrow">Référence</p>
<h2 id="std-ref">La norme, message par message.</h2>
</div>
<ul class="cards">
<li class="card"><h3><a href="/fr/pain-001/">Qu’est-ce que pain.001 ?</a></h3><p>Le message qu’une entreprise envoie pour initier un paiement, niveau par niveau, avec un exemple.</p></li>
<li class="card"><h3><a href="/fr/specifications-des-messages/">Spécifications des messages</a></h3><p>Les versions prises en charge, champ par champ.</p></li>
<li class="card"><h3><a href="/fr/feuille-de-route-iso20022/">Feuille de route de migration</a></h3><p>Chaque jalon, avec sa date et sa source.</p></li>
<li class="card"><h3><a href="/fr/corpus-d-exemples/">Corpus d’exemples</a></h3><p>Des scénarios et le XML que chacun doit produire.</p></li>
<li class="card"><h3><a href="/fr/docs/profils-bancaires/">Profils bancaires</a></h3><p>Transformez le guide d’implémentation d’une banque en règles exécutables.</p></li>
<li class="card"><h3><a href="/fr/tendances-migration-iso20022-2026/">Note d’analyse 2026</a></h3><p>Ce qui a changé cette année, et ce qu’il faut contrôler ensuite.</p></li>
</ul>
</div>
</section>
<section class="section band" aria-labelledby="std-close">
<div class="container closing">
<h2 id="std-close">Contrôlez un fichier au regard de la norme.</h2>
<p>Le bac à sable du navigateur lit un exemple sur votre propre appareil et affiche chaque constat avec sa règle.</p>
<div class="cta-row cta-row-centred"><a class="btn btn-primary" href="/fr/essayer/">Ouvrir le bac à sable</a><a class="btn btn-secondary" href="/fr/installation/">Installer les outils</a></div>
</div>
</section>
