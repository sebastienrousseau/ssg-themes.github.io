---
title: "Fait avec Static Site Generator | Halverton Capital"
description: "Comment le site d'exemple Halverton Capital, pour fonds de capital-investissement, est construit avec Static Site Generator et Skeletonic."
keywords: "Static Site Generator, Skeletonic, site de capital-investissement"
date: "2026-12-20"
layout: "page"
changefreq: "yearly"
translation_key: "made-with"
eyebrow: "Fait avec Static Site Generator"
headline: "Comment ce site de fonds est construit."
lead: "La démonstration Halverton Capital est faite de HTML et de CSS simples, rédigés une fois et publiés en anglais et en français."
name: "Halverton Capital"
short_name: "HC"
author: "SSG Theme Suite"
schema: "page"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-investment"
theme_colour: "#141414"
brand_mark: "H"
base_path: "/investment/"
label_menu: "Menu"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
locale_path: "/investment/fr/"
en_current: ""
fr_current: ' aria-current="true"'
footer_note: "Un capital patient pour les entreprises de taille intermédiaire au Royaume-Uni et en France. Une société fictive qui sert d'exemple au thème Investment."
cta_primary: "Nous contacter"
label_home: "Accueil Halverton Capital"
label_nav: "Principale"
label_langs: "Langue"
label_theme: "Changer le thème de couleur"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
label_skip: "Aller au contenu principal"
label_firm: "La société"
label_read: "À lire"
label_start: "Contact"
label_demo_content: "Contenu de démonstration."
label_legal_heading: "Mentions légales (exemple)"
legal_notice: "Halverton Capital est une société fictive créée pour présenter ce thème. Elle n'est agréée ni réglementée par aucune autorité, ne gère aucun fonds et ne propose aucun produit ni service. Rien sur ce site ne constitue une offre, une sollicitation ni un conseil en investissement, juridique ou fiscal. Les chiffres, les entreprises et les personnes sont fictifs, et les performances passées ne préjugent pas des performances futures."
nav_approach: "Approche"
nav_sectors: "Secteurs"
nav_portfolio: "Portefeuille"
nav_team: "Équipe"
nav_insights: "Analyses"
nav_responsible: "Durabilité"
nav_responsible_long: "Investissement responsable"
nav_about: "À propos du thème"
nav_contact: "Contact"
nav_legal: "Mentions légales"
slug_about: "a-propos"
slug_contact: "contact"
slug_legal: "mentions-legales"
slug_made_with: "fait-avec-static-site-generator"
label_made_with: "Fait avec Static Site Generator"
---
## Construit avec Static Site Generator

[Static Site Generator](https://static-site-generator.com/) transforme les
pages Markdown et les métadonnées de ce thème en HTML statique. Chaque page
de la démonstration Halverton Capital, de la fiche de critères aux mentions
légales, est un fichier que le serveur transmet tel quel : aucune base de
données ni aucun code applicatif ne s'exécute quand un fondateur ou un
investisseur l'ouvre. Le projet est libre et publié sur
[GitHub](https://github.com/sebastienrousseau/static-site-generator).

Le générateur produit aussi ce dont un site de fonds a besoin autour de ses
pages : les versions anglaise et française reliées entre elles, les plans du
site, les flux, un index de recherche et le fichier `llms.txt` qui indique
aux assistants d'IA ce que contient le site.

## Mis en forme avec Skeletonic

[Skeletonic](https://skeletonic.com/) fournit la feuille de style de base.
Elle se charge en premier, puis les styles propres au thème posent la palette
ivoire, noire et bordeaux, les titres à empattements et la mise en page de
chaque section.

## Vérifié à chaque construction

Chaque page charge ses scripts et ses styles depuis sa propre origine, sans
aucune requête vers un tiers, et les contrôles de la galerie mesurent le
contraste de texte AAA, les cibles de 44 pixels et la recomposition en modes
clair et sombre avant de valider une construction.

## D'autres thèmes

Ce thème fait partie de la
[galerie de thèmes SSG](https://themes.static-site-generator.com/), où chaque
thème présente un type de site différent.
