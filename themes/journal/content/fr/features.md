---
name: "rlg"
short_name: "rlg"
title: "Fonctionnalités de rlg : hors du thread, 14 formats | rlg"
description: "Ce que fait rlg : un tampon circulaire sur le thread appelant, 14 formats de sortie, des sorties natives, des passerelles et des outils."
keywords: "fonctionnalités rlg, journalisation Rust tampon circulaire, formats de journaux, journald, os_log, rlg-core, no_std, rlg-redact, rlg-otlp, rlg-mcp, rlg-cli"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "fr-FR"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Fonctionnalités"
headline: "Ce que fait rlg, et où il s'arrête"
lead: "Chaque section dit ce qu'est la fonctionnalité, quelle crate la fournit et ce qu'elle ne fait pas encore."
nav_features: "true"
---
## Journaliser hors du thread appelant

**`fire()` fait trois choses : il vérifie le niveau, enregistre d'où il a été
appelé, et pousse l'enregistrement dans un tampon circulaire.** Le tampon
contient 65 536 enregistrements. Un thread d'arrière-plan le vide par lots de
64 au plus, formate chaque enregistrement et l'écrit dans la sortie : votre
thread n'attend jamais le formatage ni les entrées-sorties.

```rust
use rlg::log::Log;
use rlg::log_format::LogFormat;

let _guard = rlg::init().unwrap();

Log::info("User authenticated")
    .component("auth-service")
    .with("user_id", 42)
    .format(LogFormat::JSON)
    .fire();
```

`rlg::init()` renvoie un `FlushGuard`. Gardez-le pendant toute la vie du
programme : le libérer écrit les enregistrements encore dans le tampon et
arrête le thread d'arrière-plan. Quand le tampon est plein, les plus anciens
enregistrements sont abandonnés pour faire de la place, et comptés. Avec la
fonctionnalité `fast-queue`, le tampon est divisé en huit fragments pour
réduire la contention entre de nombreux threads producteurs.

## Quatorze formats de sortie

**Chaque enregistrement porte son format : un même programme peut en écrire
plusieurs.**

| Famille | Formats |
| :--- | :--- |
| JSON | `JSON`, `NDJSON`, `Logstash`, `ECS` (Elastic Common Schema), `GELF` |
| Télémétrie et agents | `OTLP`, `MCP` (notifications JSON-RPC) |
| Texte | `Logfmt`, `CLF`, `ApacheAccessLog`, `W3C`, `ELF` |
| Sécurité et entreprise | `CEF`, `Log4jXML` |

Un enregistrement construit avec `Log::info(...)` et ses semblables est écrit
en `MCP`, sauf si vous appelez `.format(...)`. Les enregistrements venus de la
façade `log` utilisent le format que choisit `rlg::init()` : logfmt quand la
sortie standard est un terminal, JSON quand c'est un tube ou un fichier, et
JSON dès que `RLG_ENV=production` est défini. Les événements `tracing` sont
écrits en `MCP`, ou dans le format donné à `RlgLayer::with_format` quand vous
utilisez la couche.

Depuis la 0.0.23, les niveaux, un enregistrement emprunté et les 14 formats
forment aussi une crate à part,
[`rlg-core`](https://crates.io/crates/rlg-core) : `#![no_std]` avec `alloc`,
pour les cibles sans bibliothèque standard. rlg réexporte les niveaux et
produit son rendu par elle : son API et sa sortie ne changent pas.

## Sorties natives

**rlg écrit dans le journal propre à la plateforme, quand il en existe un.**

| Plateforme | Sortie |
| :--- | :--- |
| macOS | `os_log`, par `syslog(3)` |
| Linux | `journald`, par sa socket `/run/systemd/journal/socket` |
| Linux sans journald actif | Sortie standard |
| Partout ailleurs, y compris Windows | Sortie standard |

Définir `RLG_FALLBACK_STDOUT=1` envoie les enregistrements sur la sortie
standard, et rlg fait de même sur GitHub Actions. Une sortie fichier
`io_uring` pour Linux se trouve dans la crate derrière la fonctionnalité
`uring`, à l'état d'ébauche. Il n'y a pas de sortie native vers le journal
d'événements de Windows.

## Passerelles pour log et tracing

**`rlg::init()` enregistre rlg comme moteur de la façade `log` et comme abonné
`tracing` global**, si bien que les appels `log::info!` et `tracing::info!` de
votre code et de ses dépendances passent par le même tampon circulaire. Le
constructeur désactive l'une ou l'autre passerelle et fixe un niveau et un
format par défaut :

```rust
use rlg::log_format::LogFormat;
use rlg::log_level::LogLevel;

let _guard = rlg::builder()
    .level(LogLevel::WARN)
    .format(LogFormat::Logfmt)
    .init()
    .expect("rlg is already initialised");
```

`RUST_LOG` fixe aussi le niveau : rlg lit `RUST_LOG=debug` et
`RUST_LOG=my_crate=debug`, et garde le niveau le plus permissif qu'il trouve.
Avec la fonctionnalité `tracing-layer`, `RlgLayer` ajoute plutôt rlg à une
pile `tracing_subscriber` existante.

## Contexte des spans et export des traces

**Depuis la 0.0.19, un enregistrement émis dans des spans `tracing` porte leur
contexte.** Avec la fonctionnalité `tracing-layer`, `RlgLayer` ajoute les
champs de chaque span actif (la racine d'abord ; un span intérieur l'emporte
en cas de conflit, et les champs propres à l'événement l'emportent sur tous),
les champs remplis plus tard avec `Span::record`, le nom du span le plus
intérieur comme `span`, le chemin depuis la racine comme `span_path`, ainsi
qu'un `trace_id` et un `span_id`.

- `RlgLayer::with_span_sink` remet chaque span fermé à un
  `rlg::tracing::SpanSink` sous forme de `SpanRecord` : identifiants, parent,
  nom, horodatages, attributs, type et statut.
- `RlgLayer::with_scrub` fait passer chaque enregistrement et les attributs
  de chaque span fermé par un `rlg::tracing::Scrub`, comme le `Redactor` de
  rlg-redact.
- Le `SpanExporter` de rlg-otlp (sa fonctionnalité `tracing`) envoie les
  spans fermés au `/v1/traces` d'un collecteur en OTLP/HTTP JSON, sans les
  crates `opentelemetry`.
- Depuis la 0.0.20, un span racine créé avec un champ W3C `traceparent`
  valide rejoint cette trace, avec le span distant pour parent ; une valeur
  mal formée commence une nouvelle trace.

## Configuration et rechargement à chaud

**`Config` charge un fichier TOML, le valide et crée les chemins de journaux
dont il a besoin.**

```toml
version              = "1.0"
profile              = "production"
log_file_path        = "/var/log/rlg.log"
log_level            = "INFO"
logging_destinations = [
    { type = "File", value = "/var/log/rlg.log" },
    { type = "Stdout" },
]
log_rotation         = { Size = 10485760 }  # 10 MiB
```

Chargez-le avec `Config::load(Some("rlg.toml"))`. Avec la fonctionnalité
`tokio`, `Config::load_async` le charge sans bloquer et
`Config::hot_reload_async` interroge le fichier toutes les 250 ms et le
recharge, y compris après l'enregistrement d'un éditeur qui renomme un
nouveau fichier par-dessus l'ancien.

Le moteur ne lit pas sa destination dans la configuration de lui-même. Depuis
la 0.0.20, `rlg::engine::set_sink(PlatformSink::from_config(&config))`,
appelé avant le premier enregistrement, dirige les enregistrements vers la
première destination `File` ou `Stdout` ; une destination `Network` est
ignorée, et quand aucune ne correspond le moteur garde la sortie native
décrite plus haut. Le niveau configuré s'applique quand vous passez la
configuration chargée à `rlg::engine::ENGINE.apply_config`.

## Masquer les secrets et les données personnelles

**[rlg-redact](https://crates.io/crates/rlg-redact) nettoie un enregistrement
avant qu'il soit écrit.** `Redactor::with_defaults()` charge six motifs : les
numéros de carte, les JWT, les jetons `Authorization: Bearer`, les adresses
e-mail, les adresses IPv4 et les identifiants de clé d'accès AWS.

```rust
use rlg::log::Log;
use rlg_redact::Redactor;

let redactor = Redactor::with_defaults();
let record = Log::info("card 4111-1111-1111-1111 declined")
    .with("email", "user@example.com")
    .with("client_ip", "10.0.1.42");

redactor.scrub(record).fire();
// description "card [REDACTED] declined", email and client_ip "[REDACTED]"
```

Il nettoie le message et chaque attribut de type chaîne, y compris les chaînes
imbriquées dans des tableaux et objets JSON. Les nombres et les booléens
passent sans changement. Ajoutez vos propres motifs avec `.with_pattern(...)`
et changez le marqueur avec `.marker(...)`.

## Export vers OpenTelemetry

**[rlg-otlp](https://crates.io/crates/rlg-otlp) envoie les enregistrements en
OTLP/HTTP, encodés en JSON, à un collecteur OpenTelemetry sur le même hôte ou
dans le même pod.** Le collecteur gère ensuite le TLS, les identifiants, le
regroupement et les nouvelles tentatives vers Honeycomb, Datadog, Grafana ou
tout autre service.

```rust
use rlg_otlp::OtlpExporter;

// Defaults to http://localhost:4318/v1/logs
let exporter = OtlpExporter::builder().timeout_secs(10).build();
exporter.export_one(&record)?;
```

La crate n'embarque pas de pile TLS : elle refuse un point de terminaison
`https://` plutôt que d'envoyer les enregistrements en clair, plafonne les
en-têtes de réponse d'un collecteur à 16 Kio et met chaque requête sous
délai. La fonctionnalité par défaut `blocking` fournit `OtlpExporter` ; la
fonctionnalité `async` ajoute `AsyncOtlpExporter` sur Tokio, et la
fonctionnalité `tracing` ajoute `SpanExporter` pour les spans.

## Des journaux pour les agents d'IA, par MCP

**[rlg-mcp](https://crates.io/crates/rlg-mcp) est un serveur Model Context
Protocol qui donne à un agent d'IA un accès en lecture aux fichiers de
journaux.** Il propose quatre outils :

| Outil | Renvoie |
| :--- | :--- |
| `tail_log` | Les derniers enregistrements d'un fichier |
| `tail_logs_glob` | Les derniers enregistrements de chaque fichier correspondant à un motif |
| `filter_log` | Les enregistrements à partir d'un niveau, ou d'un composant, dans n'importe quel format |
| `summarize_errors` | Le nombre d'enregistrements de niveau ERROR ou plus, par composant |

Il propose aussi un prompt `triage_error_spike`, l'échelle des niveaux comme
ressource (`rlg://log-levels`) et un modèle de ressource pour suivre un
fichier. Il sert stdio par défaut, ou le HTTP en flux et l'ancien transport
HTTP+SSE avec `--transport`. Installez-le avec `cargo install rlg-mcp`, ou
lancez l'image de conteneur `ghcr.io/sebastienrousseau/rlg-mcp` ; il figure
dans le registre MCP sous le nom `io.github.sebastienrousseau/rlg-mcp`.

Depuis la 0.0.21, il ne lit les fichiers que sous une racine : `--root <dir>`,
sinon la variable d'environnement `RLG_MCP_ROOT`, sinon le répertoire courant
avec un avertissement. Un chemin ou un motif qui sort de la racine, par `..`,
un chemin absolu ou un lien symbolique, est refusé. Pointez votre client MCP
vers la commande `rlg-mcp` et passez-lui la racine ; `--root` devient
obligatoire à partir de la première version publiée le 2027-02-26 ou après :

```json
{ "mcpServers": { "rlg": { "command": "rlg-mcp", "args": ["--root", "/var/log/app"] } } }
```

## Outils en ligne de commande

**Deux binaires travaillent sur les fichiers de journaux depuis le shell.**
`rlg` (de la crate `rlg-cli`) filtre les enregistrements et les convertit dans
n'importe lequel des 14 formats ; `rlg-report` résume un fichier.

```bash
rlg --min-level error --format ecs app.log   # errors and worse, as ECS
rlg --component db --attr user_id=42 app.log # one component, one attribute
rlg-report app.log                           # counts, top messages, latency
```

`rlg-report` compte les enregistrements par niveau et par composant, classe
les messages les plus fréquents et, quand les enregistrements portent un
attribut `latency_ms` ou `http.latency_ms`, affiche les latences p50, p95,
p99 et maximale. `--format json` affiche le même résumé en JSON.

Les deux lisent un enregistrement par ligne, dans la forme JSON du type `Log`
de rlg : les champs `session_id`, `time`, `level`, `component`,
`description`, `format` et `attributes`. Dans la 0.0.23, ce n'est toujours
pas la forme qu'écrivent les formats `JSON` et `NDJSON` de rlg : ils ne
peuvent donc pas relire la sortie de ces formats.

Les deux binaires affichent leur propre page de manuel (`--manpage`) et leurs
complétions de shell (`--completions`), et chaque version GitHub les fournit
précompilés, avec `rlg-mcp`, pour macOS, Linux et Windows.

## Journaux d'accès pour les services tower

**[rlg-tower](https://crates.io/crates/rlg-tower) est un `tower::Layer` qui
écrit un enregistrement par réponse** pour axum, hyper et les autres services
`tower`, avec la méthode, le chemin et le statut dans le message. Il peut
copier un en-tête de requête comme `traceparent` dans le `trace_id` de
l'enregistrement : depuis la 0.0.21, l'en-tête n'est conservé que s'il s'agit
d'un `traceparent` W3C valide (dont l'identifiant de trace est repris) ou d'un
identifiant simple de 1 à 128 caractères parmi `[A-Za-z0-9._:-]`, comme un
UUID ; tout le reste est écarté.

## Tester la sortie des journaux

**[rlg-test](https://crates.io/crates/rlg-test) capture les enregistrements
dans un test** et vérifie leur niveau, leur message, leur composant, leurs
attributs et leur nombre :

```rust
use rlg::log::Log;
use rlg::log_level::LogLevel;
use rlg_test::{assert_logged, capture, LogExt};

let capture = capture();
Log::info("user authenticated")
    .component("auth")
    .with("user_id", 42_u64)
    .log_to(&capture);

assert_logged!(capture, level == LogLevel::INFO);
assert_logged!(capture, attribute "user_id" => 42_u64);
```

## WebAssembly

**[rlg-wasm](https://crates.io/crates/rlg-wasm) enveloppe rlg avec
`wasm-bindgen`** pour les navigateurs, Deno, Bun et Cloudflare Workers.
Construisez-le avec `wasm-pack build crates/rlg-wasm --target web --release`.
Une interface de composant WASI 0.2 se trouve dans la crate, à l'état
d'ébauche. Elle est publiée sur crates.io ; elle n'est pas sur npm.

## Enrichissement par processus

**[rlg-ebpf](https://crates.io/crates/rlg-ebpf) ajoute le contexte de l'hôte
à un enregistrement.** `ProcessEnricher` joint l'identifiant du processus et,
sous Unix, ceux du thread et de l'utilisateur. L'enrichisseur eBPF qui
ajouterait le contexte du noyau sous Linux est une ébauche.

## Des versions signées

**Chaque version est construite et publiée par la CI.** Les crates vont sur
crates.io par Trusted Publishing ; la version GitHub porte des binaires
précompilés pour cinq cibles avec un fichier `SHA256SUMS`, et des
nomenclatures SPDX et CycloneDX, chacune signée sans clé avec Sigstore. Les
tags de version sont signés avec la clé SSH du mainteneur. La
[page sécurité](/security/#verifying-a-release) montre comment les vérifier.
