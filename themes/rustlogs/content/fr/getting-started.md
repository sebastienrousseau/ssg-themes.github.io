---
name: "rlg"
short_name: "rlg"
title: "Bien démarrer avec rlg : un premier enregistrement | rlg"
description: "Ajoutez rlg à un projet Rust, émettez un enregistrement structuré, choisissez un format et un niveau, et voyez où il est écrit."
keywords: "démarrer avec rlg, cargo add rlg, exemple de journalisation structurée Rust, rlg init"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "getting-started"
schema: "page"
changefreq: "monthly"
eyebrow: "Bien démarrer"
headline: "Votre premier enregistrement structuré"
lead: "D'un projet Rust vide à un enregistrement JSON dans le journal du système, en un seul fichier."
nav_docs: "true"
---
## De quoi ai-je besoin ?

Rust 1.89.0 ou plus récent : la version minimale de Rust déclarée par rlg, sur
laquelle la CI construit chaque bibliothèque et chaque binaire. rlg utilise
l'édition 2024. Les sorties natives demandent macOS ou Linux ; ailleurs, y
compris sous Windows, rlg écrit sur la sortie standard.

## Comment l'ajouter ?

```bash
cargo add rlg
```

ou dans `Cargo.toml` :

```toml
[dependencies]
rlg = "0.0.23"
```

Une seule fonctionnalité Cargo est active par défaut : `config`, qui charge une
`Config` depuis des fichiers TOML et l'environnement. Le
[guide de l'API](/documentation/#cargo-features) liste chaque fonctionnalité
de chaque crate.

## Comment écrire un enregistrement ?

```rust
use rlg::log::Log;
use rlg::log_format::LogFormat;

fn main() {
    // Keep the guard for the life of the program: dropping it flushes
    // pending records and stops the background thread.
    let _guard = rlg::init().unwrap();

    Log::info("User authenticated")
        .component("auth-service")
        .with("user_id", 42)
        .format(LogFormat::JSON)
        .fire();
}
```

`Log::info` commence un enregistrement ; `Log::trace`, `debug`, `verbose`,
`warn`, `error`, `fatal` et `critical` en commencent un à un autre niveau.
`.with` ajoute un attribut de n'importe quel type sérialisable en JSON, et
`.fire()` remet l'enregistrement au thread d'arrière-plan.

## Où va l'enregistrement ?

Dans le journal de la plateforme. Sous macOS, lisez-le avec
`log show --last 1m` ; sous Linux, avec `journalctl -t <votre-binaire>` : rlg
envoie le nom du programme comme `SYSLOG_IDENTIFIER`. Pour voir les
enregistrements sur la sortie standard pendant le développement, définissez
`RLG_FALLBACK_STDOUT=1` :

```bash
RLG_FALLBACK_STDOUT=1 cargo run
```

```json
{"Attributes":{"caller":"src/main.rs:13","user_id":42},"Component":"auth-service","Description":"User authenticated","Format":"JSON","Level":"INFO","SessionID":1,"Timestamp":"2026-10-26T14:48:05.812932000Z"}
```

L'attribut `caller` enregistre le fichier et la ligne qui ont appelé `fire()`.

## Comment régler le niveau et le format par défaut ?

Utilisez le constructeur au lieu de `rlg::init()` :

```rust
use rlg::log_format::LogFormat;
use rlg::log_level::LogLevel;

let _guard = rlg::builder()
    .level(LogLevel::WARN)
    .format(LogFormat::Logfmt)
    .init()
    .expect("rlg is already initialised");
```

Le format du constructeur s'applique aux enregistrements venus de la façade
`log` ; sans lui, ils sont en logfmt dans un terminal et en JSON dans un tube
ou un fichier. Un enregistrement que vous construisez vous-même garde le
format que vous lui donnez, et il est écrit en `MCP` si vous n'en donnez
aucun. `RUST_LOG=debug` règle le niveau sans modifier le code.

## Mes appels log et tracing fonctionnent-ils encore ?

Oui. `rlg::init()` installe rlg derrière la façade `log` et comme abonné
`tracing`, de sorte que les appels existants `log::warn!` et
`tracing::info!` sont eux aussi écrits par rlg.

## Et ensuite ?

- Le [guide de l'API](/documentation/) pour les niveaux, les formats, la
  configuration et les fonctionnalités Cargo.
- Le [guide de migration](/migration/) si vous venez de `log`, `slog` ou
  `tracing`.
- Le [manuel](https://docs.rustlogs.com/manual/) et la référence de l'API sur
  [docs.rs](https://docs.rs/rlg).
