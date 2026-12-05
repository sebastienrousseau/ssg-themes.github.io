---
name: "audioanalyser"
short_name: "audioanalyser"
title: "Audio Analyser : transcription et analyse de texte avec Azure AI"
description: "Audio Analyser est un outil libre en ligne de commande, écrit en Python, qui enregistre de l'audio, le transcrit avec Azure AI Speech, analyse le texte avec Azure AI Language et rédige des recommandations avec le modèle de langage de votre choix."
keywords: "Audio Analyser, audioanalyser, transcription, reconnaissance vocale, Azure AI Speech, analyse de texte, analyse de sentiment, Python, Ollama, OpenAI, Anthropic"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "index"
language: "fr-FR"
translation_key: "index"
schema: "page"
changefreq: "weekly"
eyebrow: "Outil Python libre"
headline: "Transformez vos enregistrements en transcriptions, analyses et recommandations"
lead: "Audio Analyser enregistre ou lit votre audio, le transcrit avec Azure AI Speech, analyse le texte avec Azure AI Language et demande au modèle de langage de votre choix un résumé et des recommandations."
---
## Qu'est-ce qu'Audio Analyser ?

Audio Analyser est une application Python libre et gratuite de
[Sebastien Rousseau](https://sebastienrousseau.com/). Depuis la ligne de
commande ou un tableau de bord web local, il enregistre de l'audio,
transcrit des fichiers audio avec Azure AI Speech, effectue l'analyse de
sentiment, la reconnaissance d'entités, l'extraction d'expressions clés et
la détection de langue avec Azure AI Language, traduit les transcriptions
avec Azure AI Translator, lit du texte à voix haute, et rédige des résumés
et des recommandations avec OpenAI, Anthropic, Google Gemini, un modèle
Ollama local, ou une CLI Claude Code ou Agy connectée.

## De quoi ai-je besoin ?

Python 3.10 ou plus récent, un abonnement Azure avec des ressources Speech
et Language, et une clé pour le fournisseur de recommandations choisi
(aucune pour Ollama ni pour les fournisseurs en ligne de commande). Le
[guide de prise en main](/getting-started/) détaille l'installation.

## Où vont mes données ?

L'audio part vers Azure AI Speech pour être transcrit, et les
transcriptions vers Azure AI Language et vers votre fournisseur de
recommandations. Les résultats sont écrits dans des dossiers locaux et une
base SQLite locale. La [page sécurité](/security/) liste chaque appel
sortant.

## Est-il sur PyPI ?

Le paquet `audioanalyser` sur PyPI est en version 0.0.6, de février 2024.
Il est antérieur au choix du fournisseur et au tableau de bord actuel :
installez-le donc plutôt depuis un clone du dépôt, comme le montre le
[guide](/getting-started/).
