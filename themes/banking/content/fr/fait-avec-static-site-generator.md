---
title: "Fait avec Static Site Generator | Clearwell"
description: "Comment l’exemple Clearwell est construit : Static Site Generator produit ses pages de référence, Skeletonic met en forme le méga-menu et la lecture."
layout: "page"
language: "fr-FR"
lang_code: "FR"
site_name: "Clearwell"
label_home: "Accueil de Clearwell"
label_nav: "Navigation principale"
label_menu: "Menu"
label_theme: "Jeu de couleurs"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_language: "Changer de langue"
label_skip: "Aller au contenu principal"
label_top: "Retour en haut"
label_breadcrumb: "Fil d’Ariane"
label_home_crumb: "Accueil"
label_reviewed: "Dernière revue"
label_copy: "Copier"
label_copied: "Copié !"
label_copy_aria: "Copier l’extrait de code"
label_toc: "Sur cette page"
logo_alt: "Logo de Clearwell"
cta_label: "Essayer en direct&nbsp;&rsaquo;"
footer_tagline: "Des fichiers de paiement vérifiés avant de quitter votre poste. Remplacez cette ligne par la vôtre."
translation_key: "made-with-static-site-generator"
home_path: "/banking/fr/"
logo_url: "/banking/logo.svg"
favicon_url: "/banking/favicon.ico"
favicon_sizes: "16x16 32x32 48x48"
og_image: "https://example.com/banking/images/screenshot.png"
og_image_width: "1500"
og_image_height: "1000"
og_image_alt: "Capture d’écran de la page d’accueil du thème Banking"
cta_href: "/banking/fr/essayer/"
nav_items: "<li class=\"has-sub\"><a href=\"/banking/fr/a-propos/\">Produit</a><button type=\"button\" class=\"ap-sub-toggle\" aria-expanded=\"false\" aria-controls=\"sub-product\" aria-label=\"Ouvrir le sous-menu Produit\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M6 9l6 6 6-6\"/></svg></button><ul id=\"sub-product\" class=\"ap-sub\"><li><a href=\"/banking/fr/a-propos/\">À propos</a></li><li><a href=\"/banking/fr/essayer/\">Essayer en direct</a></li></ul></li><li class=\"has-sub\"><a href=\"/banking/fr/a-propos/#pour-qui\">Docs</a><button type=\"button\" class=\"ap-sub-toggle\" aria-expanded=\"false\" aria-controls=\"sub-docs\" aria-label=\"Ouvrir le sous-menu Docs\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M6 9l6 6 6-6\"/></svg></button><ul id=\"sub-docs\" class=\"ap-sub\"><li><a href=\"/banking/fr/a-propos/#pour-qui\">Premiers pas</a></li></ul></li>"
lang_items: "<a class=\"ap-lang-item\" href=\"/banking/\" hreflang=\"en\" lang=\"en-GB\">English</a><a class=\"ap-lang-item\" href=\"/banking/fr/\" hreflang=\"fr\" lang=\"fr-FR\">Français</a>"
footer_columns: "<div><h2 class=\"footer-heading\">Produit</h2><ul class=\"footer-links\"><li><a href=\"/banking/fr/a-propos/\">À propos</a></li><li><a href=\"/banking/fr/essayer/\">Essayer en direct</a></li></ul></div><div><h2 class=\"footer-heading\">Docs</h2><ul class=\"footer-links\"><li><a href=\"/banking/fr/a-propos/#pour-qui\">Premiers pas</a></li></ul></div>"
copyright: "&copy; 2026 Example Team. Contenu d’exemple sous licence MIT."
legal_items: "<li><a href=\"/banking/fr/a-propos/#confidentialite\">Confidentialité</a></li><li><a href=\"/banking/fr/a-propos/#conditions\">Conditions</a></li><li><a href=\"/banking/fr/a-propos/#contact\">Contact</a></li>"
founder_name: "Example Team"
founder_url: "https://example.com/"
same_as: "[]"
author: "Example Team"
date: "2026-12-20"
item_pub_date: "2026-12-20"
reviewed_on: "2026-12-20"
reviewed_on_label: "20 décembre 2026"
schema: "page"
changefreq: "monthly"
eyebrow: "Colophon"
subtitle: "Les outils derrière ces pages, et le rôle de chacun."
slug_made_with: "fait-avec-static-site-generator/"
label_made_with: "Fait avec Static Site Generator"
---

# Les outils derrière Clearwell

## Des pages compilées à l’avance

Chaque page de Clearwell, de l’accueil du produit au vérificateur de fichiers
de paiement, est du HTML simple écrit une seule fois au moment de la
construction par [Static Site Generator](https://static-site-generator.com/). Il lit le Markdown et
l’en-tête de chaque page, applique les gabarits du thème Banking et produit
côte à côte les éditions anglaise et française, reliées entre elles. Le code
du générateur est libre : il se trouve dans le
[dépôt GitHub de Static Site Generator](https://github.com/sebastienrousseau/static-site-generator).

## Mise en page et couleurs signées Skeletonic

Le méga-menu, le menu des langues, la longue colonne de référence et l’outil
dans le navigateur partagent une même feuille de style de base :
[Skeletonic](https://skeletonic.com/). Les règles propres au thème s’y ajoutent pour la palette
Clearwell, et ses couples de couleurs clairs et sombres sont contrôlés au
niveau de contraste WCAG AAA lors de la construction de la galerie.

## Rien n’est envoyé ailleurs

Aucune mesure d’audience, police ou script ne vient d’un autre domaine. La
page « Essayer en direct » vérifie un fichier d’exemple dans votre navigateur
sans rien téléverser.

Clearwell est une marque fictive. Le thème Banking fait partie de la
[galerie de thèmes pour Static Site Generator](https://themes.static-site-generator.com/).
