---
name: "audioanalyser"
short_name: "audioanalyser"
title: "Référence des commandes et de la configuration | Audio Analyser"
description: "Référence d'Audio Analyser : chaque option de ligne de commande, les variables d'environnement lues par chaque module et les dossiers dans lesquels il écrit."
keywords: "commandes audioanalyser, cli audio analyser, variables d'environnement audioanalyser"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "documentation"
schema: "page"
changefreq: "monthly"
eyebrow: "Référence"
headline: "Commandes et configuration"
lead: "Vérifiée par rapport à audioanalyser/__main__.py et aux modules de la branche principale."
nav_docs: "true"
---
## Commandes

Lancez chacune avec `python -m audioanalyser <option>` ; une tâche par
exécution.

| Option | Ce qu'elle fait | Exemple |
| :--- | :--- | :--- |
| `-rec [settings.json]` | Enregistre depuis le microphone | `-rec` |
| `-stt <fichier>` | Transcrit un fichier audio avec Azure AI Speech | `-stt meeting.wav` |
| `-ta` | Analyse chaque transcription de `TRANSCRIPTS_FOLDER` | `-ta` |
| `-sum` | Résume les transcriptions et rédige des recommandations | `-sum` |
| `-t <codes...>` | Traduit les transcriptions dans ces langues | `-t fr de` |
| `-tts <texte> <nom>` | Prononce le texte et l'enregistre sous `<nom>` | `-tts "hello" greeting` |
| `-s` | Démarre le tableau de bord sur le port 8080 | `-s` |
| `-h` | Affiche l'aide | `-h` |

## Configuration

Les réglages sont des variables d'environnement, lues depuis un fichier
`.env` dans le répertoire de travail. `env.example` documente la plupart
d'entre elles.

### Dossiers

| Variable | Utilisée par |
| :--- | :--- |
| `INPUT_FOLDER` | Enregistrement (sortie), transcription (entrée) |
| `TRANSCRIPTS_FOLDER` | Transcription (sortie), analyse, recommandations, traduction (entrée) |
| `REPORTS_FOLDER` | Analyse (sortie) |
| `RECOMMENDATIONS_FOLDER` | Recommandations (sortie) |
| `TRANSLATIONS_FOLDER` | Traduction (sortie) |
| `RECORDS_FOLDER` | Synthèse vocale (sortie) |

### Azure

| Variable | Service |
| :--- | :--- |
| `AZURE_AUDIO_TEXT_KEY`, `REGION`, `AUDIO_EXTENSION` | Azure AI Speech |
| `AZURE_LANGUAGE_ENDPOINT`, `AZURE_LANGUAGE_KEY` | Azure AI Language |
| `AZURE_TRANSLATOR_KEY`, `AZURE_TRANSLATOR_ENDPOINT`, `TRANSLATIONS_LANGUAGES` | Azure AI Translator |
| `TRANSCRIPTS_DB_TABLE_NAME`, `ANALYSIS_DB_TABLE_NAME` | Noms des tables SQLite |

### Recommandations

| Variable | Signification |
| :--- | :--- |
| `LLM_PROVIDER` | `openai` (par défaut), `anthropic`, `gemini`, `ollama`, `claude-cli`, `agy-cli` |
| `LLM_MODEL` | Modèle du fournisseur choisi ; remplace son modèle par défaut |
| `GPT3_API_KEY`, `OPENAI_MODEL` | Clé OpenAI, et l'ancien réglage de modèle |
| `ANTHROPIC_API_KEY` | Clé Anthropic |
| `GEMINI_API_KEY`, `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION` | Gemini, par clé ou via Vertex AI |
| `OLLAMA_HOST` | Serveur Ollama, `http://localhost:11434` par défaut |

### Enregistrement

`CHANNELS`, `CHUNK`, `FORMAT`, `RATE` et `RECORD_SECONDS` fixent les valeurs
d'enregistrement par défaut ; un fichier de réglages passé à `-rec` les
remplace.
