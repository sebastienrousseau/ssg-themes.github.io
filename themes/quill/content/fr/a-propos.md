---
form_origin: "https://example.com"
author: "SSG Theme Suite"
date: "2026-08-30"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
label_made_with: "Réalisé avec SSG"
locale_path: "/quill/fr/"
base_path: "/quill/"
en_current: ""
fr_current: ' aria-current="true"'
name: "Quill"
short_name: "QU"
tagline: "Notes sur la fabrication du web, lentement et volontairement."
slug_archive: "archives"
slug_about: "a-propos"
nav_home: "Accueil"
nav_archive: "Archives"
nav_about: "À propos"
cur_home: ""
cur_archive: ""
cur_about: ' aria-current="page"'
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Principal"
label_langs: "Langue"
label_theme: "Thème"
label_theme_system: "Système"
label_light: "Clair"
label_dark: "Sombre"
label_crumbs: "Fil d'Ariane"
label_pager: "Article"
label_prev: "Précédent"
label_next: "Suivant"
label_footer_nav: "Pied de page"
label_sections: "Sections"
nf_eyebrow: "404"
nf_h: "Cette page n'est pas ici"
nf_lead: "Le lien est peut-être ancien, ou l'article a été renommé. Les archives listent tout ce qui existe."
nf_cta: "Retour au blog"
footer_note: "Un thème de blog typographique pour Static Site Generator, publié sous licence MIT. Ada Whitfield est une autrice fictive."
copyright: "© 2026 SSG Theme Suite. Sous licence MIT."
screenshot_alt: "La page d'accueil de Quill : un grand logotype, une photographie pleine largeur et un en-tête sur deux colonnes pour l'essai à la une."
translation_key: "about"
title: "À propos de ce carnet et de ses contrôles | Quill"
description: "Qui écrit ce carnet d'exemple, ce que le thème Quill offre à une autrice et quels contrôles de contraste et de mise en page précèdent chaque build."
keywords: "thème de blog quill, blog typographique, à propos"
eyebrow: "Colophon"
headline: "À propos de ce carnet"
lead: "Une autrice, trois essais, et un thème qui confie la hiérarchie à la taille du texte et aux blancs."
layout: "page"
label_theme_light: "Light"
label_theme_dark: "Dark"
---

Voici le carnet d'exemple livré avec **Quill**. Son autrice, Ada Whitfield,
est fictive ; les essais, eux, ne sont pas du remplissage. Chacun met à
l'épreuve un point que le thème doit réussir : longues lignes de code,
tableaux, citations et titres qui passent à la ligne sur un écran étroit.

## Pourquoi il ressemble à cela

Quill est pensé pour des textes lus de haut en bas. Le logotype est grand et
serré, l'essai à la une s'ouvre sous une photographie pleine largeur, et son
titre fait face à son extrait sur deux colonnes. Tout le reste est noir,
blanc et gris, avec un seul accent rouille réservé aux liens. La hiérarchie
vient de la taille des caractères et de l'espacement, pas de la couleur.

## Ce que le thème offre

- Une page d'accueil avec un essai à la une et deux autres en dessous
- Une mise en page d'article avec fil d'Ariane, signature, temps de lecture
  et liens vers l'essai précédent et le suivant
- Un tableau d'archives et cette page de colophon
- Des éditions anglaise et française reliées par `translation_key`, avec des
  alternatives `hreflang` sur chaque page
- Des modes système, clair et sombre au choix du lecteur ; le texte reste
  lisible sans JavaScript

## Ce qui est contrôlé avant la mise en ligne

Les couleurs de texte doivent atteindre 7:1 sur chaque fond où elles
apparaissent, en clair comme en sombre. Quill fait partie des thèmes dont les
bordures et les anneaux de focus sont tenus à 4,5:1, au-dessus du 3:1 fixé
par le critère WCAG 1.4.11. Les pages construites sont ensuite ouvertes dans
un navigateur et mesurées : contraste du texte réellement peint, cibles de
44 sur 44 pixels, aucun défilement horizontal à partir de 320 pixels, et
aucun anneau de focus masqué par un autre élément.
