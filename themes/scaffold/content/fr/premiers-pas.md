---
name: "Scaffold"
short_name: "Framework"
author: "Your Name"
theme_color: "#0050a8"
img_origin: ""
form_origin: "https://example.com"
org_type: "Organization"
org_name: "Your Organisation"
org_url: "https://example.com/"
copyright_year: "2026"
software_name: "your-framework"
software_language: "CSS"
software_runtime: "Any modern browser"
software_repo: "https://example.com/your-framework"
software_version: "1.0.0"
software_licence: "https://opensource.org/licenses/MIT"
date: "2026-12-08"
news_publication_date: "2026-12-08"
schema: "page"
changefreq: "monthly"
language: "fr-FR"
locale: "fr_FR"
licence_note: "Publié sous licence MIT."
tagline: "Un petit framework CSS accessible : une feuille de style, des couches de cascade, des jetons clairs et sombres, et aucun JavaScript."
home_url: "/fr/"
nav_1_label: "Premiers pas"
nav_1_url: "/fr/premiers-pas/"
nav_2_label: "Composants"
nav_2_url: "/fr/composants/"
nav_3_label: "Contact"
nav_3_url: "/fr/contact/"
nav_cta_label: "Télécharger"
nav_cta_url: "/fr/premiers-pas/"
foot_a_title: "Guides"
foot_a_1_label: "Premiers pas"
foot_a_1_url: "/fr/premiers-pas/"
foot_a_2_label: "Composants"
foot_a_2_url: "/fr/composants/"
foot_b_title: "Projet"
foot_b_1_label: "Contact"
foot_b_1_url: "/fr/contact/"
foot_b_2_label: "Flux RSS"
foot_b_2_url: "/rss.xml"
foot_b_3_label: "Plan du site"
foot_b_3_url: "/sitemap.xml"
foot_c_title: "Langues"
foot_c_1_label: "English"
foot_c_1_url: "/"
foot_c_2_label: "Français"
foot_c_2_url: "/fr/"
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Navigation principale"
label_mode: "Thème de couleur"
label_top: "Retour en haut"
title: "Premiers pas | framework CSS Scaffold"
description: "Installez Scaffold avec un gestionnaire de paquets ou en un seul fichier, liez la feuille de style et redéfinissez ses jetons dans votre couche."
keywords: "installer un framework css, premiers pas, couches de cascade, jetons de design"
layout: "page"
label_credit: "Fait avec ❤️ à Londres. Construit avec"
label_and: "et"
label_light: "Clair"
label_dark: "Sombre"
label_system: "Système"
translation_key: "getting-started"
slug: "premiers-pas"
eyebrow: "Guide"
headline: "Installer, lier et personnaliser Scaffold"
lead: "Trois étapes : installer, lier, personnaliser."
---

## 1. Installer

Ajoutez le paquet avec votre gestionnaire de paquets, ou téléchargez la
feuille de style et servez-la depuis votre propre site.

```
npm install your-framework
```

## 2. Lier la feuille de style

Chargez-la avant vos propres styles, pour que vos règles arrivent ensuite
dans la cascade.

```
<link rel="stylesheet" href="/css/your-framework.min.css">
<link rel="stylesheet" href="/css/site.css">
```

## 3. Personnaliser

Redéfinissez un jeton dans votre propre couche. Rien d’autre ne change.

```
@layer site {
  :root { --accent: #0050a8; }
}
```

Ensuite, parcourez les [composants](/fr/composants/).
