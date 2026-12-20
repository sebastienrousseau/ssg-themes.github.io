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
title: "Boutons, formulaires et tableaux | framework CSS Scaffold"
description: "Les composants que Scaffold met en forme d’emblée : boutons, champs, tableaux et code, au contraste WCAG AAA avec des cibles de 44 pixels."
keywords: "composants css, boutons, formulaires, tableaux, composants accessibles"
layout: "page"
label_credit: "Fait avec ❤️ à Londres. Construit avec"
label_and: "et"
label_light: "Clair"
label_dark: "Sombre"
label_system: "Système"
translation_key: "components"
slug: "composants"
eyebrow: "Référence"
headline: "Les composants de Scaffold"
lead: "Du HTML simple, des styles finis, aucune classe nécessaire pour l’essentiel."
---

## Boutons

<div class="actions"><a class="button" href="/fr/premiers-pas/">Action principale</a> <a class="button-outline" href="/fr/contact/">Action secondaire</a></div>

Chaque bouton mesure au moins 44 pixels de haut et garde un anneau de focus visible.

## Tableaux

| Jeton | Clair | Sombre |
| --- | --- | --- |
| `--ink` | presque noir | presque blanc |
| `--accent` | bleu profond | bleu clair |
| `--line` | gris moyen | gris moyen |

## Code

Le `code` en ligne repose sur un fond doux, et les blocs passent à la ligne
sur les petits écrans :

```
.card { container-type: inline-size; }
```

## Listes

- Les titres suivent un même rythme à chaque niveau.
- Les liens sont soulignés : la couleur n’est jamais le seul repère.
- Les mises en page utilisent des propriétés logiques et s’inversent pour
  les écritures de droite à gauche.
