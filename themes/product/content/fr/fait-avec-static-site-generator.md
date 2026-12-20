---
name: "Tessaro"
short_name: "Tessaro"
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
footer_note: "Tessaro est un fabricant de vélos fictif inventé pour ce thème. Les modèles, prix, dates et caractéristiques de ces pages sont des exemples."
cta_primary: "Précommander"
locale_path: "/product/fr/"
en_current: ""
fr_current: " aria-current=\"true\""
label_home: "Accueil Tessaro"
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
title: "Fait avec Static Site Generator | Tessaro"
description: "Comment est construite la démo de lancement Tessaro : Static Site Generator écrit ses pages statiques et Skeletonic met en forme points forts et achat."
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
headline: "Comment la démo Tessaro est construite"
lead: "La démo Tessaro est un ensemble de pages statiques : pas de serveur, pas de pistage, rien de chargé depuis un autre site."
---

## Des pages simples

Chaque page de cette démonstration, de la présentation de l’Aero R1 au formulaire de précommande, est écrite en Markdown avec un en-tête de métadonnées, puis transformée en HTML statique par [Static Site Generator](https://static-site-generator.com/), un générateur libre écrit en Rust ([code source sur GitHub](https://github.com/sebastienrousseau/static-site-generator)). Aucun code serveur ni base de données derrière la page d’achat : le formulaire envoie simplement vers l’adresse que vous configurez.

## Ce qu’ajoute le générateur

La même construction associe chaque page anglaise à sa traduction française et écrit les liens de langue entre elles, ajoute les données structurées qui décrivent le vélo d’exemple et son prix d’exemple, produit les plans de site et les flux, et construit l’index derrière le bouton de recherche de l’en-tête. Elle place aussi scripts et styles dans des fichiers à empreinte, pour que les pages fonctionnent sous une politique de sécurité du contenu stricte.

## Mis en forme avec Skeletonic

La mise en page part de [Skeletonic](https://skeletonic.com/), un petit framework CSS chargé avant la feuille de style du thème. Le thème ajoute ensuite le bandeau produit, les points forts qui restent à l’écran, la grille de caractéristiques, les pastilles de finition et la page d’achat dans ses propres couches de cascade, pour l’emporter sur le framework là où les deux se recoupent.

## Vérifié avant publication

Les contrôles de la galerie imposent à ces pages le contraste WCAG AAA et des cibles de 44 pixels, les testent en petite largeur et dans les deux thèmes de couleur, et font échouer la construction si une page appelle un tiers. Découvrez les autres thèmes dans la [galerie de thèmes SSG](https://themes.static-site-generator.com/).
