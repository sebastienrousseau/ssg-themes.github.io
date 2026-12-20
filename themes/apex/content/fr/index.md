---
name: "Apex"
short_name: "AX"
title: "Apex | Thème portfolio de direction pour SSG"
description: "Apex est un thème portfolio pour consultants, dirigeants et conseils : grande photo d'accueil, chiffres sourcés et formulaire de demande."
keywords: "thème portfolio de direction, site de conseil, thème ssg, portfolio accessible"
author: "SSG Theme Suite"
date: "2026-08-11"
layout: "index"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
label_nav: "Principale"
label_menu: "Menu"
label_theme: "Thème sombre"
nav_label_home: "Accueil"
nav_label_projects: "Études de cas"
nav_label_frameworks: "Référentiels"
nav_label_about: "À propos"
nav_label_contact: "Contact"
slug_projects: "etudes-de-cas"
slug_frameworks: "referentiels"
slug_about: "a-propos"
slug_contact: "contact"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://example.com"
news_publication_date: "2026-08-11"
nav_home: "true"
hero_alt: "Un ordinateur portable posé sur un bureau en bois affiche un rapport, les mains sur le clavier."
eyebrow: "Portfolio de direction"
headline: "Un thème de portfolio qui mérite ses affirmations d'accessibilité"
lead: "Apex s'adresse aux consultants, dirigeants et conseils qui veulent un site rapide et crédible sans chaîne de construction. Chaque promesse d'accessibilité et de performance est vérifiée par une porte de qualité en intégration continue."
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
ui_case_studies: "Études de cas"
ui_frameworks: "Référentiels"
ui_specifications: "Spécifications"
ui_json_feed: "Flux JSON"
ui_built_with: "Construit avec"
ui_static_site_generator: "Static Site Generator"
ui_built_with_2: "Construit avec"
ui_made_with_ssg: "Réalisé avec SSG"
ui_wcag_2_2_aa: ". Conformité WCAG 2.2 AA vérifiée en intégration continue."
ui_language: "Langue"
locale_path: "/apex/fr/"
base_path: "/apex/"
en_current: ""
fr_current: ' aria-current="true"'
ape_view_case_studies: "Voir les études de cas"
ape_download_zip: "Télécharger le .zip"
ape_download_tar_gz: "Télécharger le .tar.gz"
ape_measured_not_asserted: "Mesuré, et non affirmé"
ape_every_figure_below_is: "Chaque chiffre ci-dessous est produit par une porte de qualité à chaque commit. Rien ici n'est un badge figé."
ape_wcag_2_2_conformance: "Conformité WCAG 2.2"
ape_verified_by_axe_core: "Vérifié par axe-core et"
ape_third_party_requests: "Requêtes tierces"
ape_no_cdn_no_webfont: "Aucun CDN, aucun hébergeur de polices, aucune mesure d'audience. Tout est servi depuis votre propre origine."
ape_lt_7_nbsp_kb: "&lt;20&nbsp;Ko"
ape_heaviest_page_compressed: "Page la plus lourde, compressée"
ape_html_plus_the_fingerprinted: "Le HTML, plus le CSS et le JS empreintés qu'il référence, maintenus sous ce budget à chaque construction par"
ape_cumulative_layout_shift: "Décalage cumulé de mise en page"
ape_every_image_carries_intrinsic: "Chaque image porte ses dimensions intrinsèques ; aucune police web tardive ne recompose la page."
ape_about_this_theme: "À propos de ce thème"
translation_key: "home"
ui_footer_work: "Travaux"
ui_footer_theme: "Thème"
ui_footer_feeds: "Flux"
ui_footer_sitemap: "Plan du site"
ui_footer_licence: "Publié sous licence MIT."
ape_tokens_aaa: "Les jetons de couleur atteignent en plus le niveau AAA de 7:1 pour le texte."
label_skip: "Aller au contenu principal"
---

## Ce que vous obtenez

Apex propose cinq types de pages (accueil, études de cas, référentiels,
à propos et contact) qui partagent un même `base.html` par héritage de
gabarit. L'en-tête, le pied de page et la navigation vivent dans des
partiels : changer une entrée de menu se fait dans un seul fichier,
plutôt que par un rechercher-remplacer dans toutes les mises en page.

Le système de couleurs est défini une fois sous forme de propriétés
personnalisées et revérifié à chaque commit par `scripts/contrast.py`. Les
paires de texte franchissent le critère WCAG 1.4.6 à 7:1, le seuil AAA, et
les bordures comme l'anneau de focus franchissent 1.4.11 à 3:1. Modifiez
un jeton et la vérification vous signale toute paire devenue insuffisante.

## Ce qu'il laisse volontairement de côté

Il n'y a ni CDN, ni hébergeur de polices, ni script de mesure d'audience,
ni bandeau de consentement, puisqu'il n'y a rien à consentir. La pile
typographique s'appuie sur les polices déjà présentes sur l'appareil :
aucune police web tardive ne vient recomposer la page.

La recherche est fournie par SSG. Le générateur place son bouton dans
l'emplacement prévu de l'en-tête et affiche les résultats dans une boîte
de dialogue dotée d'une région d'annonce polie ; le thème se contente de
l'habiller aux couleurs de la palette.

## Vous l'approprier

Commencez par `_layouts/styles.css`. Le bloc `@layer tokens`, en tête du
fichier, regroupe les couleurs, l'échelle typographique et les
espacements : changez `--accent`, lancez `make check`, et la vérification
du contraste confirme que la nouvelle valeur passe avant la mise en ligne.
