---
name: "audioanalyser"
short_name: "audioanalyser"
title: "Sécurité : où va votre audio, et signaler une vulnérabilité | Audio Analyser"
description: "Ce qu'Audio Analyser envoie à Azure et aux fournisseurs de modèles de langage, comment il gère les clés, ce que vérifie la CI et comment signaler une vulnérabilité."
keywords: "sécurité audio analyser, confidentialité azure speech, signaler une vulnérabilité"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "security"
schema: "page"
changefreq: "monthly"
eyebrow: "Sécurité"
headline: "Où va votre audio"
lead: "Audio Analyser s'exécute sur votre machine. Voici les seuls endroits où il envoie des données."
nav_security: "true"
---
## Qu'est-ce qui quitte la machine ?

| Commande | Envoie | Vers |
| :--- | :--- | :--- |
| `-stt` | L'audio | Azure AI Speech |
| `-ta` | Les transcriptions | Azure AI Language |
| `-t` | Les transcriptions | Azure AI Translator |
| `-tts` | Le texte | Azure AI Speech |
| `-sum` | Les transcriptions | Votre `LLM_PROVIDER` ; rien avec un serveur Ollama local |
| `-rec`, `-s` | Rien | En local uniquement |

Les résultats restent dans des dossiers locaux et une base SQLite locale.

## Où sont les clés ?

Dans des variables d'environnement, normalement un fichier `.env` dans le
répertoire de travail. Gardez-le hors du contrôle de version ; le
`.gitignore` du dépôt exclut `.env`.

## Peut-on exposer le tableau de bord ?

Non. `-s` démarre un serveur web de développement sans authentification,
prévu pour être utilisé sur votre propre machine. N'exposez pas le port
8080 à un réseau auquel vous ne faites pas confiance.

## Que vérifie la CI ?

Chaque push et chaque pull request vers `main` et les branches `feat/`
lance la suite de tests avec un seuil de couverture de 95 %, flake8, pylint
et bandit. Dependabot surveille les dépendances Python et les GitHub
Actions, et CodeQL analyse le code.

## Comment signaler une vulnérabilité ?

Utilisez [GitHub private vulnerability reporting](https://github.com/sebastienrousseau/audioanalyser.github.io/security/advisories/new), comme l'indique la
[politique de sécurité](https://github.com/sebastienrousseau/audioanalyser.github.io/security/policy) du dépôt. N'ouvrez pas de ticket
public. Les coordonnées lisibles par machine sont dans
[security.txt](/.well-known/security.txt).
