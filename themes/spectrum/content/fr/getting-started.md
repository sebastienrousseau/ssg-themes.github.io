---
name: "audioanalyser"
short_name: "audioanalyser"
title: "Prise en main d'Audio Analyser : installer, configurer et lancer | Audio Analyser"
description: "Clonez Audio Analyser, installez ses dépendances épinglées, configurez les clés Azure et les dossiers dans un fichier .env, puis transcrivez, analysez et résumez un premier enregistrement."
keywords: "installer audio analyser, configuration audioanalyser, clé azure speech, configuration .env"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "getting-started"
schema: "page"
changefreq: "monthly"
eyebrow: "Prise en main"
headline: "Votre première transcription avec Audio Analyser"
lead: "D'un clone tout neuf à une transcription, une analyse et un ensemble de recommandations."
nav_docs: "true"
---
## De quoi ai-je besoin ?

- **Python 3.10 ou plus récent.** La CI teste sur Python 3.10.
- **PortAudio**, pour PyAudio : `portaudio19-dev` sous Debian et Ubuntu,
  comme l'installe la CI. PyAudio ne publie des wheels que pour Windows ;
  ailleurs, pip le compile avec PortAudio.
- **Des ressources Azure :** une ressource Speech pour la transcription et
  la synthèse vocale, une ressource Language pour l'analyse, et une
  ressource Translator si vous traduisez.
- **Un fournisseur de recommandations :** une clé d'API OpenAI, Anthropic
  ou Gemini, ou un serveur Ollama local.

## Comment l'installer ?

```bash
git clone https://github.com/sebastienrousseau/audioanalyser.github.io.git
cd audioanalyser.github.io
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
```

`requirements.txt` épingle chaque dépendance avec son empreinte. Pour les
fournisseurs Anthropic ou Gemini, installez aussi leur SDK :
`pip install anthropic` ou `pip install google-genai`.

## Comment le configurer ?

Copiez le fichier d'environnement d'exemple et remplissez-le :

```bash
cp env.example .env
```

Les principaux réglages :

| Variable | Ce que c'est |
| :--- | :--- |
| `INPUT_FOLDER` | Où les enregistrements sont écrits et l'audio est lu |
| `TRANSCRIPTS_FOLDER` | Où les transcriptions sont écrites |
| `REPORTS_FOLDER` | Où vont les résultats d'analyse de texte |
| `RECOMMENDATIONS_FOLDER` | Où vont les résumés et les recommandations |
| `AZURE_AUDIO_TEXT_KEY`, `REGION` | Clé et région Azure AI Speech |
| `AZURE_LANGUAGE_ENDPOINT`, `AZURE_LANGUAGE_KEY` | Azure AI Language |
| `LLM_PROVIDER`, `LLM_MODEL` | Fournisseur et modèle de recommandations |

La [référence](/documentation/#configuration) liste les autres.

## Comment lancer une première analyse ?

```bash
python -m audioanalyser -rec            # enregistre dix secondes
python -m audioanalyser -stt meeting.wav
python -m audioanalyser -ta
python -m audioanalyser -sum
```

Ou démarrez le tableau de bord et faites la même chose depuis le
navigateur :

```bash
python -m audioanalyser -s
```

puis ouvrez `http://127.0.0.1:8080/`.
