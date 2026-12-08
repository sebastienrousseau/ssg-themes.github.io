---
name: "rlg"
short_name: "rlg"
title: "rlg : journalisation structurée pour Rust"
description: "rlg (RustLogs) est une journalisation structurée pour Rust : fire() pousse un enregistrement dans un tampon, un thread le formate et l'écrit."
keywords: "rlg, RustLogs, journalisation Rust, journalisation structurée, tampon circulaire, journald, os_log, OTLP, MCP, masquage des journaux"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "index"
language: "fr-FR"
translation_key: "index"
schema: "page"
changefreq: "weekly"
eyebrow: "Bibliothèque Rust libre"
headline: "La journalisation structurée pour Rust, sans formatage sur votre thread"
lead: "rlg pousse chaque enregistrement dans un tampon circulaire et rend la main. Un thread d'arrière-plan le formate dans l'un de 14 formats et l'écrit dans os_log sous macOS, journald sous Linux ou sur la sortie standard."
---
## Qu'est-ce que rlg ?

rlg, le projet RustLogs, est une bibliothèque de journalisation structurée
pour Rust, libre et gratuite. Vous construisez un enregistrement avec un
niveau, un message, un composant et des attributs typés, puis vous appelez
`fire()`. `fire()` vérifie le niveau et pousse l'enregistrement dans un tampon
circulaire de 65 536 emplacements ; un thread d'arrière-plan le formate et
l'écrit dans le journal de la plateforme : `os_log` sous macOS, `journald`
sous Linux, et la sortie standard ailleurs. Il est distribué sous double
licence Apache-2.0 ou MIT.

## Qu'y a-t-il d'autre dans la boîte ?

Dix crates compagnons, publiées à la même version que le moteur : un cœur
`no_std` avec les niveaux et les 14 formats (depuis la 0.0.23), des outils en
ligne de commande pour filtrer, convertir et résumer des journaux, un serveur
MCP qui donne aux agents d'IA accès aux fichiers de journaux, un exportateur
OpenTelemetry, un outil de masquage des secrets et des données personnelles,
des journaux d'accès pour les services `tower`, des aides pour les tests et
des liaisons WebAssembly. La [page des fonctionnalités](/features/) les
présente une par une.

## Quand n'est-ce pas le bon choix ?

Quand vous journalisez quelques enregistrements par seconde, un thread
d'arrière-plan et un grand tampon n'apportent rien qu'un logger synchrone ne
donne déjà. Quand vous avez besoin de `#[instrument]`, de l'échantillonnage ou
des processeurs de spans du SDK OpenTelemetry, gardez `tracing` et ajoutez-y
rlg comme couche. Quand chaque enregistrement doit survivre à un plantage,
rappelez-vous que les enregistrements attendent en mémoire que le thread
d'arrière-plan les écrive. La [FAQ](/faqs/) liste les autres limites.

## Qui le fait ?

rlg est écrit par [Sebastien Rousseau](https://sebastienrousseau.com/). Le
code source, le suivi des tickets et chaque version sont sur
[GitHub](https://github.com/sebastienrousseau/rlg) ; les crates sont sur
[crates.io](https://crates.io/crates/rlg). Pour en savoir plus, voir la
[page À propos](/about/).
