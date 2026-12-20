---
name: "Passphrase"
title: "À propos de Passphrase | Tirer et compter sans biais"
description: "Ce que génère Passphrase, comment il tire chaque caractère ou mot sans biais, comment il compte l’entropie et ce qu’il ne fait volontairement pas."
author: "SSG Theme Suite"
date: "2026-10-10"
layout: "page"
language: "fr-FR"
lang_code: "FR"
lang_change: "Changer de langue"
schema: "page"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-passphrase"
theme_colour: "#055e43"
brand_mark: "P"
footer_note: "Projet d’exemple du thème Passphrase. Chaque secret est généré sur votre propre appareil."
cta_primary: "Ouvrir la console"
eyebrow: "À propos de Passphrase"
headline: "Tirer équitablement, compter honnêtement."
lead: "Passphrase est un générateur open source d’exemple, pour qui veut savoir comment un secret a été fabriqué avant de lui faire confiance."
locale_path: "/passphrase/fr/"
base_path: "/passphrase/"
en_current: ""
fr_current: ' aria-current="true"'
label_home: "Accueil Passphrase"
label_menu: "Menu"
label_nav: "Principale"
label_langs: "Langue"
label_theme: "Changer le thème de couleur"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
label_explore: "Explorer"
label_start: "Signaler une faille"
label_demo_content: "Contenu de démonstration."
label_made_with: "Réalisé avec SSG"
nav_generator: "Générateur"
nav_diceware: "Diceware"
nav_entropy: "Entropie"
nav_audit: "Audit"
nav_about: "À propos"
nav_contact: "Contact"
slug_about: "a-propos"
slug_contact: "contact"
brand_name: "Passphrase"
brand_badge: "Démo"
repo_label: "Source"
repo_url: "https://example.com/source"
package_url: "https://example.com/package"
releases_url: "https://example.com/releases"
docs_url: "https://example.com/docs"
security_url: "https://example.com/security"
license_url: "https://example.com/licence"
cli_command: "passphrase"
footer_tagline: "Générateur open source de mots de passe, de phrases de passe et de clés pour les développeurs et les ingénieurs sécurité, dans le navigateur et le terminal."
translation_key: "about"
pp_nav_main_navigation: "Navigation principale"
pp_nav_menu: "Menu"
pp_nav_console: "Console"
pp_nav_why_bits: "Pourquoi des bits"
pp_nav_modes: "Modes"
pp_nav_terminal: "Terminal"
pp_nav_faq: "FAQ"
pp_nav_change_colour_theme: "Changer le thème de couleur"
pp_nav_system: "Système"
pp_foot_made_in_london_built: "Conçu à Londres. Construit avec <a class=\"made-with-ssg\" href=\"https://static-site-generator.com/\">SSG</a> et <a href=\"https://skeletonic.com/\">Skeletonic CSS</a>."
pp_foot_what_it_makes: "Ce qu’il produit"
pp_foot_random_passwords: "Mots de passe aléatoires"
pp_foot_diceware_passphrases: "Phrases de passe Diceware"
pp_foot_long_keys: "Clés longues"
pp_foot_honeyword_decoys: "Leurres honeywords"
pp_foot_entropy_readout: "Calcul d’entropie"
pp_foot_get_passphrase: "Obtenir Passphrase"
pp_foot_package: "Paquet"
pp_foot_source_code: "Code source"
pp_foot_releases: "Versions"
pp_foot_llms_txt_site_summary: "llms.txt (résumé du site pour les modèles de langage)"
pp_foot_agents_txt_notes_for: "agents.txt (consignes pour les agents automatisés)"
pp_foot_security: "Sécurité"
pp_foot_security_policy: "Politique de sécurité"
pp_foot_licence: "Licence"
label_skip: "Aller au contenu principal"
keywords: "à propos de Passphrase, générateur de mots de passe, Diceware, échantillonnage avec rejet, entropie"
---

Passphrase produit quatre sortes de secrets : des mots de passe aléatoires, des
phrases de passe Diceware, des clés longues et des jeux de leurres honeywords.
Il existe en console web et en outil en ligne de commande, qui partagent une
seule liste de mots et une seule règle de calcul.

## Comment un secret est tiré

Chaque caractère ou mot provient de `window.crypto.getRandomValues` dans le
navigateur, ou de la source aléatoire du système dans l’outil en ligne de
commande. L’échantillonnage avec rejet écarte toute valeur qui favoriserait une
partie du jeu : chaque caractère ou mot a exactement la même chance.

## Comment la robustesse est comptée

Pour un tirage uniforme, l’entropie vaut le nombre de tirages multiplié par les
bits de chaque tirage : environ 6,6 bits par caractère sur les 94 symboles du
clavier, et 12,9 bits par mot dans la liste Diceware de 7 776 mots. La console
affiche ce chiffre pour chaque réglage. Il décrit la méthode : il ne s’applique
plus dès qu’un résultat est retouché à la main.

## Ce que Passphrase ne fait pas

Il ne conserve, ne synchronise et ne remplit rien automatiquement, et il ne
dérive ni n’étire de clés. Les jeux de honeywords ne servent que si votre propre
service de connexion sait détecter l’essai d’un leurre.
