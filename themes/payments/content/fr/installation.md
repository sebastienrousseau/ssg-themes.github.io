---
title: "Installer Payments : Python, CLI et conteneurs"
description: "Guide d’installation d’exemple : installer le paquet, l’exécuter dans un conteneur et vérifier une installation hors ligne."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "fr-FR"
locale: "fr_FR"
hreflang: "fr"
translation_key: "installation"
name: "Payments"
short_name: "payments"
keywords: "installation, Python, pip, Docker, installation hors ligne, Payments, exemple"
url: "https://example.com/payments/fr/installation/"
permalink: "https://example.com/fr/installation/"
id: "https://example.com/fr/installation/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
twitter_title: "Installer Payments : Python, CLI et conteneurs"
twitter_description: "Guide d’installation d’exemple : installer le paquet, l’exécuter dans un conteneur et vérifier une installation hors ligne."
twitter_url: "https://example.com/fr/installation/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#1a1414"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Installer Payments : Python, CLI et conteneurs"
item_description: "Guide d’installation d’exemple : installer le paquet, l’exécuter dans un conteneur et vérifier une installation hors ligne."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Installation"
subtitle: "Trois façons d’installer la boîte à outils, et comment vérifier le résultat."
excerpt: "Guide d’installation d’exemple : installer le paquet, l’exécuter dans un conteneur et vérifier une installation hors ligne."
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
crumb: "Installation"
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

## Prérequis

Un environnement Python pris en charge et environ 50 Mo d’espace disque. Aucun accès réseau n’est nécessaire à l’exécution.

## Installer le paquet

```sh
python -m pip install payments
payments --version
```

## L’exécuter dans un conteneur

```sh
docker run --rm -v "$PWD:/data" example/payments validate -d /data/payments.csv
```

## Installations hors ligne

Téléchargez l’archive de la version et ses sommes de contrôle sur une machine connectée, vérifiez-les avec `shasum -a 256 -c SHA256SUMS`, puis copiez les deux sur le réseau isolé.

## Formats d’entrée pris en charge

Les fichiers CSV, Excel, SQLite, JSON, Parquet et MT101 sont lus directement. Le [corpus d’exemples](/fr/corpus-d-exemples/) en contient un de chaque type.
