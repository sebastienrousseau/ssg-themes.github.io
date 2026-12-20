---
name: "Product"
short_name: "Product"
author: "SSG Theme Suite"
date: "2026-12-20"
schema: "page"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-product"
theme_colour: "#f5f5f7"
base_path: "/product/"
label_explore: "Aero R1"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
footer_note: "Product est un fabricant de vélos fictif inventé pour ce thème. Les modèles, prix, dates et caractéristiques de ces pages sont des exemples."
cta_primary: "Précommander"
locale_path: "/product/fr/"
en_current: ""
fr_current: " aria-current=\"true\""
label_home: "Accueil Product"
label_menu: "Menu"
label_nav: "Principal"
label_langs: "Langue"
label_theme: "Changer le thème de couleur"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
label_skip: "Aller au contenu principal"
label_help: "Aide"
label_demo_content: "Contenu d’exemple pour la démonstration d’un thème."
nav_home: "Présentation"
nav_specs: "Caractéristiques"
nav_compare: "Comparer"
nav_compare_long: "Comparer les modèles"
nav_support: "Assistance"
nav_buy: "Précommander"
nav_contact: "Contacter l’atelier"
nav_faq: "Questions sur la précommande"
nav_about: "À propos du thème"
slug_specs: "caracteristiques"
slug_compare: "comparer"
slug_buy: "acheter"
slug_about: "a-propos"
slug_contact: "contact"
slug_made_with: "fait-avec-static-site-generator"
foot_made_with: "Fait avec Static Site Generator"
title: "Fait avec Static Site Generator | Product"
description: "Comment est construite la démo de lancement Product : Static Site Generator écrit ses pages statiques et Skeletonic met en forme points forts et achat."
keywords: "Static Site Generator, Skeletonic CSS, thème de lancement produit"
layout: "page"
page_kind: "ssg"
changefreq: "yearly"
translation_key: "made-with-ssg"
cur_home: ""
cur_specs: ""
cur_compare: ""
cur_support: ""
cur_buy: ""
eyebrow: "Fait avec Static Site Generator"
headline: "Comment la démo Product est construite"
lead: "La démo Product est un ensemble de pages statiques. Voici comment elles sont faites : pas de serveur, pas de pistage, rien de chargé depuis un autre site."
---

## Des pages simples

Chaque page de cette démo part d’un fichier Markdown, de la présentation de l’Aero R1 au formulaire de précommande. [Static Site Generator](https://static-site-generator.com/) en tire du HTML statique. C’est un générateur libre écrit en Rust ([code source sur GitHub](https://github.com/sebastienrousseau/static-site-generator)).

Ni code serveur ni base de données derrière la page d’achat. Le formulaire envoie simplement vers l’adresse que vous choisissez.

## Ce qu’ajoute le générateur

La même construction ne se contente pas d’écrire les pages :

- elle relie chaque page anglaise à sa jumelle française ;
- elle ajoute les données structurées du vélo d’exemple et de son prix ;
- elle produit les plans de site et les flux ;
- elle construit l’index du bouton de recherche de l’en-tête.

Elle range aussi scripts et styles dans des fichiers à part. Les pages tournent ainsi sous une politique de sécurité du contenu stricte : le navigateur refuse tout code venu d’ailleurs.

## Mis en forme avec Skeletonic

La mise en page part de [Skeletonic](https://skeletonic.com/), un petit framework CSS. La feuille de style du thème se charge juste après.

Le thème ajoute ensuite le bandeau produit, les points forts fixes à l’écran, la grille de caractéristiques, les pastilles de finition et la page d’achat. Là où les deux se recoupent, le thème l’emporte.

## Vérifié avant publication

Les contrôles de la galerie imposent à ces pages le contraste WCAG AAA et des cibles de 44 pixels. Ils testent chaque page en petite largeur, en mode clair et en mode sombre. La construction échoue si une page appelle un site tiers.

Découvrez les autres thèmes dans la [galerie de thèmes SSG](https://themes.static-site-generator.com/).
