---
layout: "page"
date: "2026-12-20"
changefreq: "yearly"
translation_key: "about"
name: "Ecommerce"
author: "SSG Theme Suite"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
schema: "page"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-ecommerce"
theme_colour: "#24432f"
currency: "EUR"
footer_note: "Ecommerce est une boutique fictive de mobilier et d’objets pour la maison. Ses pièces, prix, stocks et conditions sont des exemples, et rien n’est à vendre sur ce site."
locale_path: "/ecommerce/fr/"
base_path: "/ecommerce/"
en_current: ""
fr_current: " aria-current=\"true\""
label_home: "Accueil Ecommerce"
label_home_short: "Accueil"
label_menu: "Menu"
label_nav: "Acheter par catégorie"
label_langs: "Langue"
label_theme: "Changer le thème de couleur"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
label_skip: "Aller au contenu principal"
label_crumbs: "Fil d’Ariane"
label_demo_content: "Contenu de démonstration."
nav_shop: "Tout voir"
nav_shop_long: "Toutes les pièces"
cat_seating: "Assises"
cat_desks: "Bureaux"
cat_lighting: "Luminaires"
cat_decor: "Décoration"
label_footer_shop: "Boutique"
label_footer_help: "Aide"
label_footer_theme: "Ce thème"
nav_delivery: "Livraison"
nav_returns: "Retours"
nav_warranty: "Garantie"
nav_size: "Guide des dimensions"
nav_care: "Matières et entretien"
nav_contact: "Contact"
nav_about: "À propos du thème"
slug_shop: "boutique"
slug_delivery: "livraison"
slug_returns: "retours"
slug_warranty: "garantie"
slug_size: "guide-des-dimensions"
slug_care: "matieres-et-entretien"
slug_contact: "contact"
slug_about: "a-propos"
slug_made_with: "fait-avec-static-site-generator"
foot_made_with: "Fait avec Static Site Generator"
label_basket_button: "Panier"
label_basket_none: "vide"
label_basket_title: "Votre panier"
label_basket_close: "Fermer le panier"
label_basket_demo: "Boutique d’exemple : rien n’est vendu, débité ni expédié. Le panier reste dans ce navigateur."
label_basket_empty: "Votre panier est vide."
label_basket_subtotal: "Sous-total"
label_basket_note: "TVA comprise. La livraison se calcule selon le code postal au paiement, et cette démo n’a pas de paiement."
label_basket_continue: "Continuer mes achats"
label_basket_delivery: "Frais de livraison"
label_basket_remove: "Retirer"
label_basket_less: "Un de moins"
label_basket_more: "Un de plus"
label_basket_count_one: "1 article"
label_basket_count_many: "{n} articles"
label_basket_added: "Ajouté au panier : {name}."
title: "À propos du thème de boutique Ecommerce | Ecommerce"
description: "Ce que contient le thème Ecommerce, comment ses filtres et son panier de démo fonctionnent sans serveur, et comment remplacer la boutique Ecommerce."
eyebrow: "À propos du thème"
headline: "À propos de ce thème"
lead: "Ecommerce est un thème de boutique pour les petites enseignes de mobilier et d’objets. Ecommerce en est l’exemple fictif."
crumb_name: "À propos de ce thème"
crumb_home_rel: "fr/"
---

## Ce qu’il contient

Le thème compte une page d’accueil, une collection filtrable, six fiches produit et un panier de démonstration. Des pages d’aide couvrent les dimensions, les matières et l’entretien, la livraison, les retours, la garantie et le contact. Tout existe en français et en anglais.

## Des filtres sans serveur

Les filtres de la collection sont de simples liens et boutons radio. Les liens de catégorie utilisent le fragment d’adresse : le lien Assises de l’en-tête ouvre la collection déjà filtrée. Matière et prix passent par des boutons radio.

Le filtrage lui-même est en CSS et fonctionne donc sans
JavaScript. Avec JavaScript, un court script ajoute le décompte en direct
des pièces correspondantes.

## Un panier qui ne vend rien

Le panier est une fenêtre contextuelle qui garde ses lignes dans le
stockage local du navigateur. Il n’envoie aucune donnée, et il rappelle à
chaque ouverture que la boutique est un exemple. Branchez votre propre
paiement avant de prendre de vraies commandes.

## Données structurées

Chaque fiche décrit sa pièce comme un `Product` schema.org avec une
`Offer`, des informations de livraison et une politique de retour, aux prix
d’exemple. Pas d’`aggregateRating`, la note en étoiles que lisent les moteurs de recherche. Les avis d’exemple se présentent comme inventés, et leur balisage ne prétend pas être un avis.

## Des pages rapides

Les photos existent en trois largeurs, dimensions déclarées, pour que la
page ne bouge pas pendant le chargement. Les photos d’accueil et de fiche
se chargent d’abord ; les autres attendent d’approcher de l’écran.

## L’adapter

Remplacez les pièces de `content/fr/boutique/`, les cartes de
`content/fr/boutique.md` et les champs de l’accueil, puis réécrivez les
pages livraison, retours et garantie avec vos conditions. Le contrôle de contraste de la galerie vérifie les paires de couleurs au niveau WCAG AAA.
