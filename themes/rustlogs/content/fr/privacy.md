---
name: "rlg"
short_name: "rlg"
title: "Confidentialité : ce que rustlogs.com collecte | rlg"
description: "Ce que deviennent vos données sur rustlogs.com : l'hébergement sur GitHub Pages, le formulaire de contact et la préférence de thème."
keywords: "confidentialité rlg, politique de confidentialité rustlogs.com"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "privacy"
schema: "page"
changefreq: "monthly"
eyebrow: "Confidentialité"
headline: "Ce que ce site collecte"
lead: "Très peu de chose, et rien qui vous identifie, sauf si vous envoyez un message."
---
## Que stocke le site lui-même ?

Seulement votre choix de thème clair, sombre ou système, enregistré dans le
stockage local de votre navigateur pour que la page suivante l'utilise. Le
site ne dépose aucun cookie et n'exécute aucun outil de mesure d'audience.

## Qui l'héberge ?

Le site est servi par GitHub Pages, qui traite les données techniques que
porte toute requête web, comme votre adresse IP, selon sa propre politique
de confidentialité.

## Que devient un message que j'envoie ?

Le formulaire de contact est transmis à Formspree, qui le remet par e-mail.
Votre nom, votre adresse e-mail et votre message servent uniquement à vous
répondre.

## rlg envoie-t-il des données quelque part ?

Seulement là où vous le lui demandez. La bibliothèque `rlg` écrit dans le
journal de votre système ou sur la sortie standard ; `rlg-otlp` envoie les
enregistrements au collecteur OpenTelemetry que vous configurez, et `rlg-mcp`
sert des fichiers de journaux aux clients MCP qui s'y connectent. Aucune des
crates n'envoie de données au projet.
