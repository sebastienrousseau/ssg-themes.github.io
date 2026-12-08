---
name: "rlg"
short_name: "rlg"
title: "Migrer vers rlg depuis log, slog ou tracing | rlg"
description: "Comment passer un programme Rust à rlg depuis log, slog ou tracing : le démarrage, la correspondance des niveaux, et quand garder tracing."
keywords: "migration rlg, migrer depuis log, migrer depuis tracing, migrer depuis slog, alternative à env_logger"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "migration"
schema: "page"
changefreq: "monthly"
eyebrow: "Migration"
headline: "Passer un programme Rust à rlg"
lead: "Ce qui change quand vous quittez log, slog ou tracing, et quand ne pas le faire."
nav_migration: "true"
---
## Depuis log et env_logger

**Vous pouvez garder chaque appel.** Remplacez l'initialisation du logger et
rlg devient le moteur derrière la façade `log` :

```diff
-env_logger::init();
+let _guard = rlg::init().unwrap();
```

Les appels `log::info!` existants sont alors écrits par rlg. Le texte de leur
message est conservé tel quel ; pour obtenir des attributs typés plutôt que
des valeurs formatées dans le message, réécrivez l'appel avec l'API fluide :

```diff
-info!("user_id={user_id} authenticated");
+rlg::log::Log::info("authenticated").with("user_id", user_id).fire();
```

## Depuis tracing

**Les événements se traduisent un pour un ; pour les spans, gardez
tracing.** Un enregistrement rlg construit avec l'API fluide est un événement
plat avec des attributs :

```diff
-tracing::info!(user_id = 42, region = "eu-west-1", "authenticated");
+rlg::log::Log::info("authenticated")
+    .with("user_id", 42_u64)
+    .with("region", "eu-west-1")
+    .fire();
```

Si vous dépendez des spans ou de `#[instrument]`, gardez `tracing` et
ajoutez-y rlg. `rlg::init()` installe rlg comme abonné `tracing`, et avec la
fonctionnalité `tracing-layer`, `RlgLayer` ajoute rlg à une pile d'abonnés
existante. Depuis la 0.0.19, chaque enregistrement porte les champs des spans
actifs, le `span` et le `span_path`, ainsi qu'un `trace_id` et un `span_id` ;
le `SpanExporter` de rlg-otlp envoie les spans fermés à un collecteur
OpenTelemetry, et depuis la 0.0.20 un span racine doté d'un champ
`traceparent` poursuit une trace venue d'un autre service. Voir
[le contexte de span](/features/#span-context-and-trace-export).

## Depuis slog

**Il n'y a pas de contexte hérité.** Le contexte clé-valeur `o!(...)` de slog
n'a pas d'équivalent direct : chaque enregistrement rlg est autonome.
Enveloppez la partie commune dans une fonction :

```rust
use rlg::log::Log;

fn service_log(msg: &str) -> Log {
    Log::info(msg).component("api")
}

service_log("authenticated").with("user_id", user_id).fire();
```

Le canal de `slog-async` n'est pas nécessaire : le moteur de rlg sort déjà
les enregistrements du thread appelant.

## Correspondance des niveaux

| log, tracing, slog | rlg |
| :--- | :--- |
| `trace!` | `Log::trace` |
| `debug!` | `Log::debug` |
| `info!` | `Log::info` |
| `warn!` | `Log::warn` |
| `error!` | `Log::error` |
| `crit!` de slog | `Log::critical` |

rlg ajoute `Log::verbose` et `Log::fatal`.

## Depuis une ancienne version de rlg

rlg en est à la 0.0.x, et les changements incompatibles sont marqués
**Breaking** dans son
[CHANGELOG](https://github.com/sebastienrousseau/rlg/blob/main/CHANGELOG.md).
Chaque crate de l'espace de travail est publiée à la même version : mettez-les
à jour ensemble. Le code écrit pour la 0.0.3, la version que décrivait
l'ancien site, utilisait `Log::new(...)` avec des arguments positionnels et un
appel asynchrone `log()` ; l'API actuelle est le constructeur présenté sur la
[page de démarrage](/getting-started/).

Les guides complets se trouvent dans le
[manuel](https://github.com/sebastienrousseau/rlg/tree/main/docs/migration).
