---
name: "Passphrase"
title: "À propos de Passphrase : générateur de mots de passe pour SSG"
description: "Comment le thème Passphrase présente une génération locale de mots de passe avec une entropie vérifiable côté client."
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
footer_note: "Contenu d'exemple sous licence MIT. L'entropie est générée entièrement sur votre machine."
cta_primary: "Explorer le générateur"
eyebrow: "À propos du thème"
headline: "Intégrité cryptographique par défaut."
lead: "Une page d'exemple pour un générateur de mots de passe sans dépendance, que les équipes de sécurité et les développeurs peuvent inspecter."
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
label_start: "Contacter l'équipe de sécurité"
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
footer_tagline: "Générateur de mots de passe et de phrases de passe Diceware sans dépendance, pour les développeurs, les ingénieurs sécurité et les personnes soucieuses de leur vie privée."
translation_key: "about"
---

Cette page d'exemple décrit un générateur de mots de passe conçu pour les équipes
qui veulent une transparence totale sur la génération de leurs clés et mots de passe.

Le générateur s'exécute entièrement côté client à l'aide des primitives natives du navigateur
(`window.crypto.getRandomValues`) et d'algorithmes bien documentés.

## Piliers essentiels

1. **Isolation côté client** : la Content Security Policy interdit les connexions réseau sortantes, l'analyse d'audience tierce et l'exécution de code dynamique.
2. **Tables Diceware standard** : une liste de 7 776 mots anglais distincts, un mot pour cinq lancers de dé.
3. **Robustesse au sens de la théorie de l'information** : l'entropie de Shannon donne des mesures de robustesse reproductibles, sans notation subjective.
4. **Accessibilité** : objectifs de contraste WCAG 2.2 AAA sur l'ensemble des contrôles interactifs.
