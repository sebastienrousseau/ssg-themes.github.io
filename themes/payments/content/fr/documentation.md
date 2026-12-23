---
title: "Référence de l’API et de la CLI : commandes et codes"
description: "Référence de l’API d’exemple et de la boîte à outils Payments : points d’accès, commandes, codes de sortie et format d’un constat de validation."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "fr-FR"
locale: "fr_FR"
hreflang: "fr"
translation_key: "documentation"
name: "Payments"
short_name: "payments"
keywords: "référence de l’API, ligne de commande, codes de sortie, ISO 20022, Payments, exemple"
url: "https://example.com/payments/fr/documentation/"
permalink: "https://example.com/fr/documentation/"
id: "https://example.com/fr/documentation/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
twitter_title: "Référence de l’API et de la CLI : commandes et codes"
twitter_description: "Référence de l’API d’exemple et de la boîte à outils Payments : points d’accès, commandes, codes de sortie et format d’un constat de validation."
twitter_url: "https://example.com/fr/documentation/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#101318"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Référence de l’API et de la CLI : commandes et codes"
item_description: "Référence de l’API d’exemple et de la boîte à outils Payments : points d’accès, commandes, codes de sortie et format d’un constat de validation."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Référence"
subtitle: "Points d’accès, commandes, options, codes de sortie et format d’un constat."
excerpt: "Référence de l’API d’exemple et de la boîte à outils Payments : points d’accès, commandes, codes de sortie et format d’un constat de validation."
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
crumb: "Référence"
parent_url: "/fr/developpeurs/"
parent_label: "Développeurs"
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

## Commandes

| Commande | Rôle |
| --- | --- |
| `payments validate` | Contrôle les données sources au regard des règles d’un schéma de paiement |
| `payments generate` | Produit un document pain.001 et le contrôle au regard du schéma XSD |
| `payments serve` | Démarre le service REST |

## Codes de sortie

| Code | Signification |
| --- | --- |
| 0 | Tous les contrôles ont réussi |
| 1 | Au moins un constat |
| 2 | Le fichier d’entrée n’a pas pu être lu |

## Constats

Chaque constat est un enregistrement indiquant la ligne, la colonne, l’identifiant de la règle et un message. Conservez les constats à côté du fichier de paiement afin qu’un relecteur puisse voir ce qui a été contrôlé.

## Configuration

Les options se définissent en ligne de commande ou dans un fichier `payments.toml` placé dans le répertoire de travail. Les options de la ligne de commande sont prioritaires.
