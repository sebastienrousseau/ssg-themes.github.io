---
name: "Vista"
short_name: "PR"
title: "Démonstration | Vista, thème d'informatique spatiale"
description: "Demandez un essayage ou une démonstration d'un casque fictif. Le formulaire de Vista montre comment le thème gère une prise de rendez-vous."
keywords: "vista contact, démonstration de casque, rendez-vous d'essayage"
author: "SSG Theme Suite"
date: "2026-09-16"
news_publication_date: "2026-09-16"
layout: "contact"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
schema: "page"
changefreq: "yearly"
copyright_year: "2026"
form_origin: "https://example.com"
form_action: "https://example.com/enquiries"
nav_contact: "true"
eyebrow: "Démonstrations"
headline: "Essayez-le avant de décider"
lead: "Un essayage dure environ une demi-heure : profondeur du joint occultant, taille du bandeau et visite guidée des environnements. Le formulaire part vers l'adresse indiquée dans les métadonnées de cette page."
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
ui_features: "Fonctionnalités"
ui_specifications: "Spécifications"
ui_primary: "Principale"
ui_features_2: "Fonctionnalités"
ui_specifications_2: "Spécifications"
ui_json_feed: "JSON Feed"
ui_built_with: "Construit avec"
ui_static_site_generator: "Static Site Generator"
ui_made_with_ssg: "Réalisé avec SSG"
ui_language: "Langue"
locale_path: "/vista/fr/"
base_path: "/vista/"
en_current: ""
fr_current: ' aria-current="true"'
translation_key: "contact"
slug_contact: "contact"
slug_features: "fonctionnalites"
slug_specs: "specifications"
ui_skip_link: "Aller au contenu principal"
ui_sitemap: "Plan du site"
ui_company: "Entreprise"
ui_product: "Produit"
ui_feeds: "Flux"
ui_footer_note: "Thème de démonstration : l'appareil, ses caractéristiques et les chiffres de ces pages sont fictifs et ne décrivent aucun produit réel."
ui_form_name: "Votre nom"
ui_form_email: "Adresse e-mail"
ui_form_email_hint: "Utilisée uniquement pour fixer votre rendez-vous."
ui_form_message: "Ce que vous aimeriez essayer, et où"
ui_form_submit: "Demander une démonstration"
---

## Ce qu'il faut nous indiquer

- **Le lieu souhaité.** En studio, ou dans vos bureaux pour une équipe.
- **Si vous portez des lunettes.** L'essayage comprend alors une
  vérification des inserts optiques.
- **Ce que vous voulez essayer.** Lire des documents, regarder un film ou
  développer pour la plateforme : chaque usage a sa visite guidée.

Le casque et les studios sont fictifs. Rien de ce que vous envoyez ne
parvient à quiconque tant que le formulaire n'est pas relié à un vrai
service.

## Relier le formulaire à votre service

Renseignez dans `form_action`, parmi les métadonnées de cette page,
l'adresse qui doit recevoir les demandes de rendez-vous ; elle pointe au
départ vers une adresse `example.com` de démonstration. La politique de
sécurité du contenu de Vista accepte l'envoi de formulaires vers ce site et
vers une seule autre origine, `form_origin` : modifiez les deux champs
ensemble, sinon le navigateur bloquera la requête.
