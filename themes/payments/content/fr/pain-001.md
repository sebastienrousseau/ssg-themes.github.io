---
title: "Qu’est-ce que le pain.001 ? Initiation de virement ISO 20022"
description: "Introduction au message ISO 20022 pain.001 : à quoi il sert, comment il est structuré et ce qui distingue ses versions."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "fr-FR"
locale: "fr_FR"
hreflang: "fr"
translation_key: "pain-001"
name: "Payments"
short_name: "payments"
keywords: "pain.001, ISO 20022, initiation de virement, CustomerCreditTransferInitiation, exemple"
url: "https://example.com/payments/fr/pain-001/"
permalink: "https://example.com/fr/pain-001/"
id: "https://example.com/fr/pain-001/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
twitter_title: "Qu’est-ce que le pain.001 ? Initiation de virement ISO 20022"
twitter_description: "Introduction au message ISO 20022 pain.001 : à quoi il sert, comment il est structuré et ce qui distingue ses versions."
twitter_url: "https://example.com/fr/pain-001/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#101318"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Qu’est-ce que le pain.001 ? Initiation de virement ISO 20022"
item_description: "Introduction au message ISO 20022 pain.001 : à quoi il sert, comment il est structuré et ce qui distingue ses versions."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "La norme ISO 20022 expliquée"
subtitle: "Le message qu’une entreprise envoie à sa banque pour initier un ou plusieurs virements."
excerpt: "Introduction au message ISO 20022 pain.001 : à quoi il sert, comment il est structuré et ce qui distingue ses versions."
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
crumb: "pain.001"
parent_url: "/fr/normes/"
parent_label: "Normes"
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

## Le message en un paragraphe

`pain.001` (CustomerCreditTransferInitiation) est le message ISO 20022 qu’une entreprise envoie à sa banque pour demander un ou plusieurs virements. La banque le contrôle, puis convertit chaque ordre de paiement en messages interbancaires tels que `pacs.008`.

## Structure

Un document comporte trois niveaux :

1. **En-tête de groupe** (`GrpHdr`) : l’identifiant du message, l’heure de création, le nombre de transactions et le total de contrôle.
2. **Informations de paiement** (`PmtInf`) : le débiteur, son compte et son agent, la date d’exécution demandée et le mode de paiement.
3. **Transaction de virement** (`CdtTrfTxInf`) : une par paiement, avec le montant, le créancier et les informations de remise.

## Versions

Le message existe en plusieurs versions publiées. Les banques indiquent celles qu’elles acceptent dans leurs guides d’implémentation (MIG) ; les versions récentes ajoutent les adresses structurées et une identification plus riche des parties.

## Un exemple minimal

```xml
<CdtTrfTxInf>
  <PmtId><EndToEndId>INV-1001</EndToEndId></PmtId>
  <Amt><InstdAmt Ccy="EUR">150.00</InstdAmt></Amt>
  <Cdtr><Nm>Example Supplier</Nm></Cdtr>
  <RmtInf><Ustrd>Invoice 1001</Ustrd></RmtInf>
</CdtTrfTxInf>
```
