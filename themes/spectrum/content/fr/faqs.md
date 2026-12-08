---
name: "audioanalyser"
short_name: "audioanalyser"
title: "Questions fréquentes sur Audio Analyser | Audio Analyser"
description: "Réponses sur Audio Analyser : ce qu'il fait, ce dont il a besoin, PyPI, l'usage en local, les fournisseurs, le tableau de bord, les versions de Python prises en charge et la licence."
keywords: "faq audio analyser, audioanalyser pypi, audio analyser hors ligne, audio analyser ollama"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "faqs"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Questions fréquentes"
lead: "La réponse courte d'abord ; chacune renvoie, quand elle existe, à la page qui donne le détail."
nav_faqs: "true"
---
## Qu'est-ce qu'Audio Analyser ?

Une application Python qui enregistre, transcrit et analyse de l'audio avec
Azure AI, et rédige des recommandations avec un modèle de langage. Voir les
[fonctionnalités](/features/).

## Ai-je besoin d'Azure ?

Oui, pour la transcription, l'analyse, la traduction et la synthèse vocale.
Seule l'étape des recommandations peut fonctionner sans service cloud, avec
Ollama.

## Puis-je l'installer depuis PyPI ?

PyPI propose la version 0.0.6 de février 2024, sans le choix du
fournisseur. Installez-le depuis un clone ; voir la
[prise en main](/getting-started/).

## Les transcriptions peuvent-elles rester sur ma machine ?

Les recommandations le peuvent, avec `LLM_PROVIDER=ollama`. La transcription
elle-même passe toujours par Azure AI Speech. Voir la
[page sécurité](/security/#what-leaves-the-machine).

## Quel modèle de langage utilise-t-il ?

`gpt-4.1-mini` d'OpenAI par défaut ; Anthropic, Gemini, Ollama et deux
fournisseurs en ligne de commande sont aussi pris en charge. Voir les
[fournisseurs](/providers/).

## Y a-t-il une interface graphique ?

Oui : `python -m audioanalyser -s` démarre un tableau de bord local sur le
port 8080. Voir [le tableau de bord](/features/#the-dashboard).

## Quelles versions de Python sont prises en charge ?

Python 3.10 ou plus récent ; la CI tourne sur 3.10.

## Sous quelle licence est-il publié ?

Le dépôt porte la licence Apache 2.0 et la licence MIT. Voir les
[conditions](/terms/).
