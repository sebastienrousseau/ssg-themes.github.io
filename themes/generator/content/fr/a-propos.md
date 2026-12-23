---
name: "Generator"
title: "À propos de Generator | Comment les mots sont tirés"
description: "Comment Generator tire chaque mot et chaque caractère sans biais, comment il compte la robustesse en bits, et ce que ce générateur d’exemple laisse de côté."
keywords: "à propos de Generator, générateur de phrase de passe, Diceware, échantillonnage avec rejet, entropie"
author: "SSG Theme Suite"
date: "2026-10-10"
layout: "page"
language: "fr-FR"
lang_code: "FR"
schema: "page"
copyright_year: "2026"
form_origin: "https://example.com"
theme_style: "style-generator"
theme_colour: "#fbfbfd"
footer_note: "Generator est une marque fictive, exemple du thème Generator. Chaque résultat de cette page est généré sur votre propre appareil."
locale_path: "/generator/fr/"
base_path: "/generator/"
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
brand_name: "Generator"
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
translation_key: "about"
eyebrow: "À propos de Generator"
headline: "Tirer équitablement, compter honnêtement."
lead: "Generator crée des phrases de passe et des mots de passe dans votre navigateur, et montre comment il s’y prend. C’est un outil d’exemple pour qui vérifie avant de faire confiance."
lang_change: "Changer de langue"
label_langs: "Langue"
en_current: ''
fr_current: ' aria-current="true"'
---
Vous obtenez deux types de résultat : des phrases de passe faites de mots tirés
au hasard et des mots de passe aléatoires. Tout se passe dans la page, sans
compte ni serveur.

## Comment Generator tire chaque mot

Chaque mot ou caractère provient de `window.crypto.getRandomValues`.
Certains nombres favoriseraient une partie de la liste. Generator les
écarte et tire de nouveau.

Chacun des 7 776 mots a donc exactement la même chance. Il en va de même
pour chaque caractère des jeux que vous cochez.

## La robustesse, comptée en bits

Pour un tirage équitable, la robustesse en bits vaut le nombre de tirages
multiplié par le log₂ du nombre de choix. Cela donne 12,9 bits par mot. Un
caractère apporte de 3,3 à 6,5 bits, selon les jeux cochés.

Ce chiffre décrit la méthode. Dès que vous retouchez un résultat à la main,
il n’est plus exact.

## Ce que Generator laisse de côté

Il ne conserve, ne synchronise et ne remplit aucun mot de passe, et il ne dérive
ni n’étire de clés. Rangez le résultat dans le gestionnaire de mots de passe que
vous utilisez déjà.

## La liste de mots de l’EFF

Les phrases de passe utilisent la grande liste de mots de l’EFF.
L’Electronic Frontier Foundation la publie sous licence CC BY 3.0 US. Les
mots sont en anglais.
