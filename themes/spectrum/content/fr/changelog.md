---
name: "audioanalyser"
short_name: "audioanalyser"
title: "Journal des modifications : changements récents d'Audio Analyser | Audio Analyser"
description: "Les changements récents d'Audio Analyser d'après son historique Git : fournisseurs Anthropic, Gemini et Ollama, barrières de qualité, rapports de couverture et corrections de dépendances."
keywords: "journal des modifications audio analyser, notes de version audioanalyser"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "changelog"
schema: "page"
changefreq: "monthly"
eyebrow: "Journal des modifications"
headline: "Changements récents"
lead: "D'après les pull requests fusionnées du dépôt. L'historique complet est sur GitHub."
---
## Depuis la v0.0.7

- **Avis de sécurité des dépendances corrigés :** aiohttp 3.14.4, certifi
  2026.10.23, multidict 6.9.1, setuptools 84.2.1 et urllib3 2.8.0, avec des
  versions minimales dans `pyproject.toml` pour qu'aucune version affectée
  ne puisse être résolue.
- **Jeton de CI au moindre privilège :** le workflow Python lit par défaut
  et seule la tâche de publication écrit.
- **Ce site** reconstruit avec Static Site Generator 0.0.69, déployé par
  GitHub Actions.

## Plus tôt en 2026

- **Plus de fournisseurs de recommandations** (#42) : Anthropic, Gemini et
  Ollama aux côtés d'OpenAI, choisis avec `LLM_PROVIDER`.
- **Barrières de qualité appliquées** (#43) : pylint et bandit rejoignent
  la suite de tests et flake8 en CI, avec un seuil de couverture.
- **Rapports de couverture** (#44, #45) vers Codecov.
- **Journal de publication** (#46) : la tâche de publication rédige un
  véritable journal des modifications.

L'[historique des commits](https://github.com/sebastienrousseau/audioanalyser.github.io/commits/main) et les
[versions publiées](https://github.com/sebastienrousseau/audioanalyser.github.io/releases) contiennent chaque changement.
