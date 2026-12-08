---
name: "audioanalyser"
short_name: "audioanalyser"
title: "Contribuer à Audio Analyser | Audio Analyser"
description: "Comment signaler un bogue, proposer une fonctionnalité ou envoyer une modification à Audio Analyser : installation, exécution des tests et des linters, et ouverture d'une pull request."
keywords: "contribuer à audio analyser, développement audioanalyser, pytest"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "contribute"
schema: "page"
changefreq: "monthly"
eyebrow: "Contribuer"
headline: "Contribuer à Audio Analyser"
lead: "Les signalements de bogues, les corrections de documentation et le code sont tous les bienvenus."
---
## Comment signaler un bogue ou demander une fonctionnalité ?

[Ouvrez un ticket](https://github.com/sebastienrousseau/audioanalyser.github.io/issues) avec les étapes pour reproduire, ce que
vous attendiez et ce qui s'est passé, ainsi que votre version de Python et
votre système d'exploitation. Signalez plutôt les problèmes de sécurité par
e-mail, comme l'explique la
[page sécurité](/security/#how-do-i-report-a-vulnerability).

## Comment installer le dépôt ?

```bash
git clone https://github.com/sebastienrousseau/audioanalyser.github.io.git
cd audioanalyser.github.io
pip install -r requirements.txt pytest pytest-cov flake8 pylint bandit
```

## Comment vérifier une modification ?

```bash
pytest                                # tests, seuil de couverture de 95 %
flake8
pylint audioanalyser/
bandit -c .bandit.yml -r audioanalyser/
```

Les tests remplacent PyAudio par un substitut lorsque PortAudio n'est pas
installé, et écartent les tests d'intégration qui exigent un serveur Ollama
actif ; lancez-les avec `pytest -m integration`.

## Comment envoyer une modification ?

Créez une branche, faites la modification avec ses tests, lancez les
vérifications ci-dessus et ouvrez une pull request vers `main`.

## Et ce site ?

Les sources du site se trouvent dans `_posts/` et `_layouts/` du même
dépôt ; `make build` le construit et le vérifie.
