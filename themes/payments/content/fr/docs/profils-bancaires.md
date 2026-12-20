---
title: "Créer un profil bancaire privé pour la validation"
description: "Guide d’exemple : transformer le guide d’implémentation d’une banque en profil de validation privé, sans qu’il quitte votre réseau."
layout: "page"
date: "2026-01-15T08:00:00+00:00"
author: "SSG Theme Suite"
language: "fr-FR"
locale: "fr_FR"
hreflang: "fr"
translation_key: "docs-bank-profiles"
name: "Payments"
short_name: "payments"
keywords: "profil bancaire, guide d’implémentation, MIG, validation ISO 20022, exemple"
url: "https://example.com/payments/fr/docs/profils-bancaires/"
permalink: "https://example.com/fr/docs/profils-bancaires/"
id: "https://example.com/fr/docs/profils-bancaires/"
banner: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
banner_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
banner_width: "1200"
banner_height: "742"
image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
image_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
twitter_card: "summary_large_image"
twitter_image: "https://cloudcdn.pro/stocks/images/clark-van-der-beken-xApC8DIiD54-1200.webp"
twitter_image_alt: "Couches bleues abstraites, carte sociale d’exemple du thème Payments."
twitter_title: "Créer un profil bancaire privé pour la validation"
twitter_description: "Guide d’exemple : transformer le guide d’implémentation d’une banque en profil de validation privé, sans qu’il quitte votre réseau."
twitter_url: "https://example.com/fr/docs/profils-bancaires/"
changefreq: "weekly"
charset: "utf-8"
robots: "index, follow"
theme_color: "#1a1414"
type: "website"
category: "Technology"
managing_editor: "hello@example.com (SSG Theme Suite)"
webmaster: "hello@example.com"
item_title: "Créer un profil bancaire privé pour la validation"
item_description: "Guide d’exemple : transformer le guide d’implémentation d’une banque en profil de validation privé, sans qu’il quitte votre réseau."
item_pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
pub_date: "Thu, 15 Jan 2026 08:00:00 +0000"
last_build_date: "Thu, 15 Jan 2026 08:00:00 +0000"
eyebrow: "Guide"
subtitle: "Transformer le guide d’implémentation de votre banque en profil validé, en interne."
excerpt: "Guide d’exemple : transformer le guide d’implémentation d’une banque en profil de validation privé, sans qu’il quitte votre réseau."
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
crumb: "Profils bancaires"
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

## Pourquoi un profil

Chaque banque publie un guide d’implémentation (MIG) qui restreint le schéma ISO 20022 : champs obligatoires, codes autorisés et longueurs maximales. Un profil traduit ces règles afin que les fichiers soient contrôlés à leur aune.

## Étapes

1. Récupérez le guide d’implémentation de la banque A pour la version de message que vous transmettez.
2. Décrivez chaque règle sous la forme d’un chemin de champ, d’une condition et d’un message.
3. Enregistrez les règles dans un fichier de profil, dans votre propre dépôt.
4. Exécutez `payments validate --profile bank-a.toml` sur un fichier réputé correct, puis sur un fichier réputé erroné.

## Le garder privé

Un profil décrit votre relation bancaire. Conservez-le dans votre propre dépôt et ne le téléversez jamais nulle part.
