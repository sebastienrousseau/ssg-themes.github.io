---
name: "Dicewright"
title: "Fait avec Static Site Generator | Dicewright"
description: "Comment Static Site Generator produit l’outil de phrases de passe Dicewright en pages statiques, et comment Skeletonic met en forme ses commandes, sans traceur."
keywords: "Static Site Generator, SSG, Skeletonic, générateur de phrases de passe statique"
author: "SSG Theme Suite"
date: "2026-10-10"
layout: "page"
language: "fr-FR"
lang_code: "FR"
schema: "page"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-generator"
theme_colour: "#07523d"
brand_mark: "D"
footer_note: "Dicewright est une marque fictive, exemple du thème Generator. Chaque résultat de cette page est généré sur votre propre appareil."
locale_path: "/generator/fr/"
base_path: "/generator/"
alt_locale_path: "/generator/"
alt_lang: "en"
alt_lang_code: "EN"
alt_lang_name: "English"
label_skip: "Aller au contenu principal"
label_theme: "Changer le thème de couleur"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_theme_system: "Système"
nav_menu: "Menu"
nav_label: "Navigation principale"
nav_generator: "Générateur"
nav_method: "Fonctionnement"
nav_privacy: "Confidentialité"
nav_uses: "Usages"
nav_faq: "FAQ"
nav_cta: "Générer"
nav_about: "À propos"
nav_contact: "Contact"
slug_about: "a-propos"
slug_contact: "contact"
slug_made_with: "fait-avec-static-site-generator"
foot_made_with: "Fait avec Static Site Generator"
brand_name: "Dicewright"
brand_badge: "Exemple"
repo_url: "https://example.com/source"
releases_url: "https://example.com/releases"
security_url: "https://example.com/security"
license_url: "https://example.com/licence"
footer_tagline: "Un générateur gratuit de phrases de passe et de mots de passe qui fonctionne dans votre navigateur et ne garde rien."
foot_tool: "Générateur"
foot_generator: "Créer une phrase de passe"
foot_method: "Fonctionnement"
foot_dice: "La tirer aux dés"
foot_privacy: "Confidentialité"
foot_project: "Projet"
foot_source: "Code source"
foot_releases: "Versions"
foot_llms: "llms.txt"
foot_legal: "Mentions"
foot_security: "Politique de sécurité"
foot_licence: "Licence"
foot_wordlist: "Liste de mots de l’EFF (CC BY 3.0 US)"
translation_key: "made-with"
eyebrow: "Fait avec Static Site Generator"
headline: "Un générateur construit par un générateur."
lead: "Cet outil d’exemple tient en quelques fichiers statiques : aucun serveur ne calcule votre phrase de passe, et aucun ne le pourrait."
---

Dicewright est construit avec [Static Site Generator](https://static-site-generator.com/), un
générateur de sites open source écrit en Rust ([code source sur GitHub](https://github.com/sebastienrousseau/static-site-generator)),
et mis en forme avec [Skeletonic](https://skeletonic.com/).

## Ce que fait Static Site Generator ici

Il transforme le Markdown et l’en-tête de chaque page en HTML simple, en
anglais et en français, avec les liens entre les deux éditions, les plans du
site et le résumé `llms.txt`. Chaque page porte une politique de sécurité du
contenu limitée à sa propre origine, et les scripts comme les feuilles de style
sont verrouillés par des empreintes d’intégrité. La liste de mots voyage dans
le script de la page : une fois la page chargée, plus rien n’est à télécharger
pour générer.

## Ce que fait Skeletonic ici

Skeletonic fournit la couche de base de la feuille de style : la remise à zéro,
l’échelle typographique et d’espacement, et des réglages accessibles par
défaut. Le thème construit par-dessus sa carte d’outil, ses curseurs et ses dés.

## Voir d’autres thèmes

Generator est l’un des thèmes de la [galerie des thèmes SSG](https://themes.static-site-generator.com/), où
chaque thème est vérifié avant publication : contraste AAA, usage au clavier et
poids des pages.
