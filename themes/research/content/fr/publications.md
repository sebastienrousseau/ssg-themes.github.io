---
name: "Research"
short_name: "AT"
title: "Textes au long cours et références | Research"
description: "Parcourez les publications d’exemple : essais au long cours et documents de référence, classés avec leur date et leur sujet."
keywords: "research publications, index de recherche, écriture technique"
author: "SSG Theme Suite"
date: "2026-08-11"
news_publication_date: "2026-08-11"
layout: "papers"
language: "fr"
lang_code: "FR"
lang_change: "Changer de langue"
base_path: "/research/"
en_current: ''
fr_current: ' aria-current="true"'
schema: "page"
tags: ["reference", "method"]
changefreq: "monthly"
copyright_year: "2026"
form_origin: "https://example.com"
nav_papers: "true"
eyebrow: "Publications"
headline: "Textes au long cours et références"
lead: "Les publications accueillent les travaux trop longs pour un article. Des entrées de démonstration suivent."
translation_key: "papers"
slug_articles: "articles/"
slug_papers: "publications/"
slug_about: "a-propos/"
slug_contact: "nous-contacter/"
label_skip: "Aller au contenu principal"
label_home: "Accueil"
label_langs: "Langue"
label_articles: "Articles"
label_papers: "Publications"
label_about: "À propos"
label_contact: "Nous contacter"
footer_writing: "Écrits"
footer_hub: "Le site"
footer_feeds: "Flux"
footer_built: "Réalisé avec"
footer_sitemap: "Plan du site"
footer_licence: "Publié sous licence MIT."
footer_colophon: "Réalisé avec Static Site Generator (SSG). Conformité WCAG 2.2 AA vérifiée en intégration continue."
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

## Ce qui a sa place ici

Tout ce qu'un lecteur imprimerait, citerait, ou consulterait de nouveau avec
une question précise : spécifications, notes de méthode, rapports de mesure,
prises de position.

Le critère n'est pas la longueur mais le retour. Le lecteur vient-il
chercher une section plutôt que tout lire ? Alors le texte a sa place ici,
et il lui faut un sommaire.

## Conventions de référence

| Élément | Convention |
| --- | --- |
| Intertitres | Casse de phrase, formulation stable |
| Dates | ISO 8601 dans `datetime`, forme longue visible |
| Figures | Numérotées, légendées, décrites en texte alternatif |
| Tableaux | Ligne d'en-tête marquée par `<th scope="col">` |
| Corrections | Note datée en tête, texte d'origine barré |

## Accessibilité des documents longs

Les tableaux larges vont dans le `.table-wrap` du thème, qui leur donne
leur propre zone de défilement. Le corps de la page ne défile jamais
sur le côté à 320 px : vous évitez une erreur WCAG 1.4.10 fréquente dans
l'écriture technique.

Les niveaux de titre progressent un à un. Sauter de `h2` à `h4` casse le plan
du document sur lequel s'appuient les utilisateurs de lecteurs d'écran.
