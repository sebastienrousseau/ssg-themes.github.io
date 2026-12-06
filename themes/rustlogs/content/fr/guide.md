---
name: "rlg"
short_name: "rlg"
title: "Guide de l'API rlg : enregistrements, formats | rlg"
description: "Un guide de l'API de rlg : émettre un enregistrement, les niveaux, les 14 formats, le constructeur, la configuration TOML et les crates."
keywords: "api rlg, rlg Log, rlg LogLevel, rlg LogFormat, configuration toml rlg, fonctionnalités cargo rlg"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "guide"
schema: "page"
changefreq: "monthly"
eyebrow: "Guide de l'API"
headline: "Comment s'articule l'API de rlg"
lead: "Les types et les options entre lesquels choisir, avec la référence complète sur docs.rs."
nav_docs: "true"
---
## Construire un enregistrement

Un enregistrement est un `rlg::log::Log`. Commencez-le avec un constructeur de
niveau, complétez-le, puis émettez-le :

| Appel | Ce qu'il fait |
| :--- | :--- |
| `Log::info(msg)`, `Log::warn(msg)`, ... | Commence un enregistrement à ce niveau, avec un message |
| `.component(name)` | Nomme la partie du programme d'où il vient |
| `.with(key, value)` | Ajoute un attribut ; la valeur peut être de tout type `Serialize` |
| `.format(LogFormat::...)` | Choisit comment cet enregistrement est écrit |
| `.fire()` | Vérifie le niveau et pousse l'enregistrement dans le tampon circulaire |

## Niveaux

Les sévérités, de la plus basse à la plus haute, sont `TRACE`, `DEBUG`,
`VERBOSE`, `INFO`, `WARN`, `ERROR`, `FATAL` et `CRITICAL`. `ALL`, `NONE` et
`DISABLED` complètent `LogLevel` comme réglages de filtre. Un enregistrement
sous le niveau configuré est abandonné dans `fire()`, avant d'atteindre le
tampon.

## Formats

`LogFormat` a 14 variantes : `JSON`, `NDJSON`, `ECS`, `GELF`, `Logstash`,
`OTLP`, `MCP`, `Logfmt`, `CLF`, `CEF`, `ELF`, `W3C`, `ApacheAccessLog` et
`Log4jXML`. La [page des fonctionnalités](/features/#fourteen-output-formats)
les regroupe par usage.

Depuis la 0.0.23, `LogLevel`, une vue empruntée `Record` et les 14 formats
résident dans [`rlg-core`](https://crates.io/crates/rlg-core), une crate
`#![no_std]` qui n'a besoin que de `alloc` et écrit par `core::fmt::Write`.
rlg réexporte les types de niveau à leurs anciens chemins et produit le rendu
de `Log` par elle : aucun code n'a besoin de bouger. `LogFormat`, le moteur,
les sorties et la configuration restent dans rlg, car ils ont besoin de la
bibliothèque standard.

## Initialisation

| Appel | Effet |
| :--- | :--- |
| `rlg::init()` | Démarre le moteur avec les valeurs par défaut et renvoie un `FlushGuard` |
| `rlg::builder().level(..)` | Fixe le niveau minimal |
| `.format(..)` | Fixe le format des enregistrements venus de la façade `log` |
| `.without_log()` | Laisse la façade `log` telle quelle |
| `.without_tracing()` | Laisse l'abonné `tracing` global tel quel |
| `.init()` | Démarre le moteur ; échoue si rlg ou un autre logger est déjà installé |

## Variables d'environnement

| Variable | Effet |
| :--- | :--- |
| `RUST_LOG` | Fixe le niveau, sous la forme `RUST_LOG=debug` ou `RUST_LOG=my_crate=debug` |
| `RLG_ENV=production` | Fait du JSON le format des enregistrements venus de la façade `log` |
| `RLG_FALLBACK_STDOUT` | Écrit sur la sortie standard au lieu de la sortie native |
| `RLG_TUI=1` | Lance un tableau de bord en direct dans le terminal (avec la fonctionnalité `tui`) |

## Fichier de configuration

`rlg::config::Config` lit du TOML : `version`, `profile`, `log_file_path`,
`log_level`, `log_format`, `logging_destinations` (`File`, `Stdout` ou
`Network`), `log_rotation` et `env_vars`. `Config::load(Some("rlg.toml"))` le
charge et le valide ; avec la fonctionnalité `tokio`, `Config::load_async` et
`Config::hot_reload_async` le chargent de façon asynchrone et suivent ses
modifications. Le chargement demande la fonctionnalité `config`, active par
défaut.

Le moteur ne choisit pas sa sortie à partir du fichier de lui-même. Depuis la
0.0.20, `rlg::engine::set_sink(PlatformSink::from_config(&config))`, appelé
avant le premier enregistrement, dirige les enregistrements vers la première
destination `File` ou `Stdout` ; une destination `Network` est ignorée, et
sans destination correspondante le moteur garde la sortie native.
`rlg::engine::ENGINE.apply_config(&config)` applique le niveau. Le
[README de la crate](https://github.com/sebastienrousseau/rlg/blob/main/crates/rlg/README.md#configuration)
liste chaque champ.

## Fonctionnalités Cargo

Deux fonctionnalités sont actives par défaut : `config` dans `rlg` et
`blocking` dans `rlg-otlp`. Toutes les autres sont désactivées. `rlg-cli`,
`rlg-report`, `rlg-mcp`, `rlg-tower`, `rlg-test` et `rlg-wasm` n'ont pas de
fonctionnalités propres.

| Fonctionnalité | Crate | Par défaut | Ajoute |
| :--- | :--- | :--- | :--- |
| `config` | `rlg` | Active | `Config::load`, `load_async`, `save_to_file`, `set`, le rechargement à chaud et `TryFrom<env::Vars>` |
| `tokio` | `rlg` | Inactive | `Config::load_async` et le rechargement à chaud par interrogation |
| `tui` | `rlg` | Inactive | Un tableau de bord en direct dans le terminal, lancé par `RLG_TUI=1` |
| `tracing-layer` | `rlg` | Inactive | `RlgLayer`, un `tracing_subscriber::Layer` avec le contexte des spans, `with_scrub` et `with_span_sink` |
| `fast-queue` | `rlg` | Inactive | Un tampon circulaire à huit fragments pour de nombreux producteurs concurrents |
| `uring` | `rlg` | Inactive | La sortie fichier `io_uring` sous Linux, une ébauche |
| `debug_enabled` | `rlg` | Inactive | Des diagnostics détaillés du moteur lui-même |
| `blocking` | `rlg-otlp` | Active | `OtlpExporter` sur `std::net`, sans dépendance propre |
| `async` | `rlg-otlp` | Inactive | `AsyncOtlpExporter` sur Tokio |
| `tracing` | `rlg-otlp` | Inactive | `SpanExporter` : les spans fermés vers le `/v1/traces` d'un collecteur |
| `tracing` | `rlg-redact` | Inactive | `Redactor` comme `rlg::tracing::Scrub` pour `RlgLayer::with_scrub` |
| `ebpf` | `rlg-ebpf` | Inactive | L'ébauche `EbpfEnricher` sous Linux |

Avec `default-features = false, features = ["tracing-layer"]`, rlg se compile
sans `config`, `toml` ni `envy`. Les crates compagnons dépendent de rlg sans
ses fonctionnalités par défaut, et ne réintroduisent donc pas `config`.

## Les crates de l'espace de travail

Les onze sont sur crates.io et publiées ensemble, à la même version.

| Crate | Ce qu'elle est |
| :--- | :--- |
| [`rlg`](https://crates.io/crates/rlg) | Le moteur : tampon circulaire, thread d'arrière-plan, 14 formats, sorties natives |
| [`rlg-core`](https://crates.io/crates/rlg-core) | Depuis la 0.0.23 : `LogLevel`, un `Record` emprunté et les 14 formats sur `core::fmt::Write`, pour les cibles `no_std` + `alloc` ; rlg réexporte les niveaux |
| [`rlg-cli`](https://crates.io/crates/rlg-cli) | Le binaire `rlg` : filtrer et convertir des fichiers de journaux |
| [`rlg-report`](https://crates.io/crates/rlg-report) | Le binaire et la bibliothèque `rlg-report` : des résumés de journaux |
| [`rlg-mcp`](https://crates.io/crates/rlg-mcp) | Un serveur MCP sur des fichiers de journaux |
| [`rlg-otlp`](https://crates.io/crates/rlg-otlp) | L'export OTLP/HTTP vers un collecteur OpenTelemetry |
| [`rlg-redact`](https://crates.io/crates/rlg-redact) | Le masquage des secrets et des données personnelles |
| [`rlg-tower`](https://crates.io/crates/rlg-tower) | Des journaux d'accès pour les services `tower` |
| [`rlg-test`](https://crates.io/crates/rlg-test) | Capturer des enregistrements et les vérifier dans les tests |
| [`rlg-wasm`](https://crates.io/crates/rlg-wasm) | Des liaisons WebAssembly |
| [`rlg-ebpf`](https://crates.io/crates/rlg-ebpf) | L'enrichissement par processus ; l'enrichisseur eBPF est une ébauche |

## Où est la référence complète ?

La référence de l'API est sur [docs.rs/rlg](https://docs.rs/rlg), une page par
crate. Le [manuel](https://docs.rustlogs.com/manual/index.html) contient les tutoriels,
les guides pratiques, l'architecture et les décisions de conception.
