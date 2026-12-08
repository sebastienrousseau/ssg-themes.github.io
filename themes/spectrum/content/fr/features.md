---
name: "audioanalyser"
short_name: "audioanalyser"
title: "Fonctionnalités : enregistrement, transcription, analyse et recommandations | Audio Analyser"
description: "Ce que fait Audio Analyser : enregistrement au microphone, transcription avec Azure AI Speech, analyse de texte avec Azure AI Language, recommandations de six fournisseurs de modèles de langage, traduction, synthèse vocale et tableau de bord local."
keywords: "fonctionnalités audio analyser, transcription azure speech, analyse de texte azure, analyse de sentiment, recommandations llm, synthèse vocale, traduction"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Fonctionnalités"
headline: "Ce que fait Audio Analyser, et où il s'arrête"
lead: "Chaque section dit ce que fait la commande, quel service elle utilise et où elle écrit ses résultats."
nav_features: "true"
---
## Enregistrement

**`-rec` enregistre depuis le microphone par défaut** dans `INPUT_FOLDER`.
Par défaut, il enregistre dix secondes d'audio mono 16 bits à 44,1 kHz.
Passez un fichier JSON pour changer les canaux (un ou deux), la fréquence
d'échantillonnage (de 8 000 à 48 000 Hz), le format d'échantillon et la
durée :

```bash
python -m audioanalyser -rec settings.json
```

L'enregistrement utilise PyAudio, qui a besoin de la bibliothèque PortAudio
sur la machine.

## Transcription

**`-stt` transcrit un fichier audio avec Azure AI Speech.** Il gère les
longs enregistrements par reconnaissance continue, et enregistre chaque
transcription en texte et en JSON dans `TRANSCRIPTS_FOLDER`, avec une ligne
dans une base SQLite.

```bash
python -m audioanalyser -stt meeting.wav
```

## Analyse de texte

**`-ta` analyse chaque transcription `.txt` de `TRANSCRIPTS_FOLDER`** avec
Azure AI Language : sentiment, entités nommées, expressions clés et langue
du texte. Les résultats vont dans `REPORTS_FOLDER` en texte et en JSON, avec
un résumé dans SQLite.

## Recommandations

**`-sum` envoie chaque transcription à un modèle de langage** et écrit un
résumé avec des recommandations dans `RECOMMENDATIONS_FOLDER`. Le
fournisseur se choisit avec `LLM_PROVIDER` : `openai` (par défaut),
`anthropic`, `gemini`, `ollama`, `claude-cli` ou `agy-cli`. La
[page des fournisseurs](/providers/) les présente un par un.

## Traduction et synthèse vocale

**`-t` traduit les transcriptions avec Azure AI Translator** dans les
langues indiquées, par exemple `-t fr de`, et les écrit dans
`TRANSLATIONS_FOLDER`. **`-tts` lit un texte à voix haute avec Azure AI
Speech** et enregistre le fichier audio :

```bash
python -m audioanalyser -tts "hello" greeting
```

## Le tableau de bord

**`-s` démarre un serveur web local sur le port 8080** avec un tableau de
bord pour enregistrer, transcrire, analyser, produire des recommandations
et lire les résultats, et les mêmes actions en points d'accès HTTP. Il
sert le dossier `dashboard/` du dépôt : lancez-le donc depuis un clone.

## Où il s'arrête

- Il a besoin d'Azure : la transcription, l'analyse, la traduction et la
  synthèse vocale n'ont pas d'alternative hors ligne dans le code.
- La ligne de commande traite une tâche par exécution ; aucune commande
  unique ne lance toute la chaîne.
- Les dossiers et les clés viennent de variables d'environnement,
  généralement un fichier `.env` ; il n'a pas de fichier de configuration
  propre.
