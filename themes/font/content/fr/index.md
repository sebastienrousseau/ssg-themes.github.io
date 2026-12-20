---
name: "Font"
short_name: "Font"
logo: ""
logo_type: ""
img_origin: ""
banner: ""
banner_local: "images/screenshot.png"
org_type: "Organization"
org_url: "https://example.com/"
org_same_as: ""
copyright_years: "2026"
typeface_name: "Font"
date: "2026-12-08"
translation_key: "index"
layout: "index"
schema: "page"
changefreq: "monthly"
title: "Font : thème pour sites de spécimens de caractères"
description: "Présentez les graisses d’une police de caractères et son usage sur le Web dans une page éditoriale qui laisse au lecteur la place de comparer les styles."
keywords: "police de caractères, fonte, polices web, linéale, spécimen, graisses, styles"
nav_1_current: "true"
has_semibold: "true"
family: "Font"
sample: "Voix ambiguë d’un cœur qui, au zéphyr, préfère les jattes de kiwis."
sample_attrs: ""
eyebrow: "Spécimen de caractères"
headline: "Font, linéale humaniste"
lead: "Une linéale humaniste aux formes ouvertes et à grand œil, dessinée pour la lecture à l’écran, en romain et en italique dans cinq graisses."
cta_download: "Télécharger Font"
cta_download_href: "https://example.com/download.zip"
cta_other: "Font hébreu"
cta_other_href: "/fr/hebreu/"
cta_other_lang: ""
styles_title: "Graisses et styles"
brand_lead: "Votre"
brand_tail: "Police"
org_name: "Votre fonderie"
author: "Votre fonderie"
label_search: "Rechercher"
label_search_placeholder: "Rechercher sur le site…"
label_search_close: "fermer"
label_search_navigate: "parcourir"
label_search_open: "ouvrir"
typeface_description: "Une linéale humaniste en romain et en italique, déclinée en cinq graisses, avec une extension hébraïque."
typeface_designer: "Typographe"
typeface_designer_2: ""
nav_1_label: "Latin"
nav_1_url: "/fr/"
nav_2_label: "Hébreu"
nav_2_url: "/fr/hebreu/"
nav_3_label: "Licence"
nav_3_url: "/fr/licence/"
nav_4_label: ""
foot_a_1_label: "Font"
foot_a_1_url: "/fr/"
foot_a_2_label: "Font hébreu"
foot_a_2_url: "/fr/hebreu/"
foot_a_3_url: "https://example.com/download.zip"
foot_b_1_url: "/fr/licence/"
foot_b_2_url: "https://example.com/changelog/"
foot_b_3_url: "https://example.com/source/"
foot_c_1_label: "llms.txt"
foot_c_1_url: "/llms.txt"
foot_c_2_url: "/sitemap.xml"
language: "fr-FR"
dir: "ltr"
lang_code: "FR"
lang_change: "Changer de langue"
label_langs: "Langue"
en_current: ""
fr_current: " aria-current=\"true\""
home_rel: "fr/"
label_skip: "Aller au contenu principal"
label_home: "Accueil de Font"
label_menu: "Menu"
label_nav: "Navigation principale"
label_theme: "Thème de couleurs"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
foot_a_title: "Police de caractères"
foot_a_3_label: "Télécharger"
foot_b_title: "Projet"
foot_b_1_label: "Licence"
foot_b_2_label: "Journal des modifications"
foot_b_3_label: "Fichiers sources"
foot_c_title: "Ce site"
foot_c_2_label: "Plan du site"
foot_licence: "Les fontes conservent les mentions de licence qui y sont intégrées ; ce texte d’exemple est publié sous licence MIT."
label_made_with: "Fait avec Static Site Generator"
slug_made_with: "fr/fait-avec-static-site-generator/"
label_w200: "Léger 200"
label_w200i: "Léger italique 200"
label_w400: "Normal 400"
label_w400i: "Italique 400"
label_w500: "Demi-gras 500"
label_w500i: "Demi-gras italique 500"
label_w700: "Gras 700"
label_w700i: "Gras italique 700"
label_w900: "Extra-gras 900"
label_w900i: "Extra-gras italique 900"
---
## Utiliser les polices web

Chaque feuille de style déclare une règle `@font-face` par graisse et
par style : une page ne télécharge donc que les fontes qu’elle utilise.
Liez la feuille de style des fontes latines, et celle des fontes
hébraïques sur les pages qui en ont besoin :

```html
<link rel="stylesheet" href="/votre-police.css">
```

Nommez ensuite la famille dans votre propre CSS. Ce thème la lit dans
une seule propriété personnalisée, si bien que chaque titre, chaque
libellé et chaque ligne du spécimen la suivent :

```css
:root { --font-specimen: "Font"; }
```

## Licences

Les fichiers de police sont publiés tels qu’ils ont été reçus, avec les
mentions de droits d’auteur et de licence qui y sont intégrées. Lisez la
[page Licence](/fr/licence/) avant de les redistribuer.
