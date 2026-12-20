---
title: "Security pas à pas : l'approbation d'une commande"
description: "Comment Security signe une commande avec votre clé de sécurité, comment le serveur la vérifie et quels algorithmes protègent chaque étape."
keywords: "guide Security, modèle de sécurité, clé d'accès, clé de sécurité matérielle, vérificateur"
date: "2026-12-08"
layout: "page"
language: "fr-FR"
hreflang: "fr"
locale: "fr_FR"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
last_reviewed: "2026-12-08"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
eyebrow: "Guide"
headline: "Comment Security approuve une commande"
subtitle: "De la clé posée sur votre bureau à la commande exécutée sur le serveur, étape par étape."
name: "Security"
short_name: "Security"
author: "Votre entreprise"
brand_name: "Security"
brand_dot: "."
label_home: "page d'accueil"
label_skip: "Aller au contenu"
label_theme: "Thème de couleurs :"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
label_sitemap: "Plan du site"
repo_url: "https://example.com/your-tool/source/"
repo_label: "Code source de Security"
logo: ""
logo_type: ""
touch_icon: ""
img_origin: ""
banner: ""
banner_local: "images/screenshot.png"
banner_alt: "Page d'accueil de Security"
org_type: "Organization"
org_name: "Votre entreprise"
org_url: "https://example.com/"
copyright_years: "2026"
licence_lead: "Security est distribué sous"
licence_label: "licence MIT"
licence_url: "https://example.com/your-tool/licence/"
app_name: "Security"
app_description: "Un outil en ligne de commande qui n'exécute une commande à distance qu'après une nouvelle approbation donnée par une clé de sécurité matérielle."
app_category: "SecurityApplication"
app_os: "macOS, Linux, Windows"
app_license: "https://opensource.org/license/mit"
label_nav: "Navigation principale"
translation_key: "guide"
home_rel: "fr/"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
en_current: ""
fr_current: ' aria-current="true"'
label_search: "Rechercher"
search_placeholder: "Rechercher sur le site…"
search_close: "fermer"
search_navigate: "parcourir"
search_open: "ouvrir"
search_none: "Aucun résultat"
search_none_for: "Aucun résultat pour « {q} »"
search_count_one: "{n} résultat trouvé"
search_count: "{n} résultats trouvés"
---
## La vie d'une commande

Vous tapez une commande sur votre ordinateur. Security demande au serveur
un défi à usage unique, votre clé de sécurité le signe dès que vous la
touchez, et la requête signée part vers le serveur par SSH.

```sh
security mon-serveur "uptime"
```

## Le modèle de sécurité

Le serveur confie chaque session à un vérificateur avant toute exécution.
Le vérificateur contrôle la signature au regard des clés qu'il connaît,
refuse un défi qu'il a déjà vu et refuse une requête signée pour un autre
site.

## Algorithmes

Les signatures reposent sur les algorithmes que prend en charge votre clé
de sécurité. Les requêtes sont chiffrées avant de quitter votre
ordinateur. Les notes de version indiquent ce qui est post-quantique
aujourd'hui et ce qui ne l'est pas encore.
