---
name: "audioanalyser"
short_name: "audioanalyser"
title: "Fournisseurs de recommandations : OpenAI, Anthropic, Gemini, Ollama et CLI | Audio Analyser"
description: "Les six fournisseurs de modèles de langage qu'Audio Analyser peut utiliser pour les résumés et les recommandations, leurs modèles par défaut, leur mode d'authentification et la destination de vos transcriptions."
keywords: "fournisseurs llm audio analyser, openai, anthropic claude, google gemini, llm local ollama, cli claude code"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "providers"
schema: "page"
changefreq: "monthly"
eyebrow: "Fournisseurs"
headline: "Choisissez qui lit vos transcriptions"
lead: "Réglez LLM_PROVIDER sur l'un des six moteurs. Le reste d'Audio Analyser fonctionne de la même façon quel que soit votre choix."
nav_providers: "true"
---
## Les six fournisseurs

| `LLM_PROVIDER` | Modèle par défaut | Authentification | Installation supplémentaire |
| :--- | :--- | :--- | :--- |
| `openai` (par défaut) | `gpt-4.1-mini` | `GPT3_API_KEY` | Aucune |
| `anthropic` | `claude-opus-5` | `ANTHROPIC_API_KEY`, ou une session `ant auth login` enregistrée | `pip install anthropic` |
| `gemini` | `gemini-2.5-flash` | `GEMINI_API_KEY`, ou Vertex AI avec `GOOGLE_CLOUD_PROJECT` | `pip install google-genai` |
| `ollama` | `llama3.1` | Aucune | Un serveur Ollama actif avec le modèle téléchargé |
| `claude-cli` | Celui de la CLI | Une CLI Claude Code connectée | La CLI |
| `agy-cli` | Celui de la CLI | Une CLI Agy connectée | La CLI |

`LLM_MODEL` remplace le modèle par défaut de n'importe quel fournisseur.
Pour `openai`, l'ancien réglage `OPENAI_MODEL` fonctionne encore lorsque
`LLM_MODEL` n'est pas défini.

## Lequel garde mes données en local ?

`ollama`. Il s'adresse au serveur indiqué par `OLLAMA_HOST`,
`http://localhost:11434` par défaut : avec un serveur local, les
transcriptions ne quittent jamais la machine. Tous les autres fournisseurs
envoient les transcriptions à leur service.

## Et si le SDK manque ?

Les SDK des fournisseurs ne sont importés qu'à l'usage : en installer un
n'oblige jamais à installer les autres. Choisir un fournisseur dont le SDK
n'est pas installé s'arrête sur une erreur qui nomme le paquet à
installer, et une valeur inconnue de `LLM_PROVIDER` liste les noms
valides.
