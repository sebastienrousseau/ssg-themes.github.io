---
title: "Chargeur MT101 : migrer les ordres hérités vers ISO 20022"
description: "Page produit d’exemple d’un chargeur qui convertit les messages MT101 de demande de virement en documents pain.001."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "fr-FR"
locale: "fr_FR"
hreflang: "fr"
translation_key: "loader-mt101"
name: "Payments"
short_name: "payments"
keywords: "MT101, pain.001, migration ISO 20022, conversion SWIFT MT, exemple"
url: "https://example.com/payments/fr/chargeur-mt101/"
permalink: "https://example.com/fr/chargeur-mt101/"
id: "https://example.com/fr/chargeur-mt101/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
twitter_title: "Chargeur MT101 : migrer les ordres hérités vers ISO 20022"
twitter_description: "Page produit d’exemple d’un chargeur qui convertit les messages MT101 de demande de virement en documents pain.001."
twitter_url: "https://example.com/fr/chargeur-mt101/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#101318"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Chargeur MT101 : migrer les ordres hérités vers ISO 20022"
item_description: "Page produit d’exemple d’un chargeur qui convertit les messages MT101 de demande de virement en documents pain.001."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Migration des formats hérités"
subtitle: "Convertir les messages MT101 de demande de virement en pain.001, avec des constats de conversion explicites."
excerpt: "Page produit d’exemple d’un chargeur qui convertit les messages MT101 de demande de virement en documents pain.001."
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
crumb: "Migration MT101"
parent_url: "/fr/solutions/"
parent_label: "Solutions"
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

## Pourquoi convertir

De nombreux systèmes de trésorerie produisent encore des messages MT101. Le chargeur les lit et produit un document pain.001, en signalant chaque champ qu’il a dû transposer ou n’a pas pu reprendre.

## Fonctionnement

1. Analyser les blocs et les champs du MT101.
2. Faire correspondre chaque champ à son élément ISO 20022.
3. Signaler toute perte d’information sous forme de constat.
4. Valider le résultat au regard du schéma XSD.

## Utilisation

```sh
payments generate -d transfers.mt101 -t pain.001.001.09 -o out/
```
