---
name: "rlg"
short_name: "rlg"
title: "rlg features: off-thread logging, 14 formats | rlg"
description: "What rlg does: a ring buffer on the calling thread, 14 output formats, native sinks, tracing bridges, trace export, redaction and tools."
keywords: "rlg features, Rust ring buffer logging, log formats, journald, os_log, rlg-core, no_std, rlg-redact, rlg-otlp, rlg-mcp, rlg-cli"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
translation_key: "features"
schema: "page"
changefreq: "monthly"
eyebrow: "Features"
headline: "What rlg does, and where it stops"
lead: "Each section says what the feature is, which crate provides it and what it does not do yet."
nav_features: "true"
---
## Logging off the calling thread

**`fire()` does three things: it checks the level, records where it was
called from, and pushes the record into a ring buffer.** The buffer holds
65,536 records. A background thread drains it in batches of up to 64, formats
each record and writes it to the sink, so your thread never waits on
formatting or I/O.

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

`rlg::init()` returns a `FlushGuard`. Keep it for the life of the program:
dropping it writes the records still in the buffer and stops the background
thread. When the buffer is full, the oldest records are dropped to make room
and counted. With the `fast-queue` feature, the buffer is split into eight
shards to reduce contention between many producing threads.

## Fourteen output formats

**Each record carries its format, so one program can write several.**

| Family | Formats |
| :--- | :--- |
| JSON | `JSON`, `NDJSON`, `Logstash`, `ECS` (Elastic Common Schema), `GELF` |
| Telemetry and agents | `OTLP`, `MCP` (JSON-RPC notifications) |
| Text | `Logfmt`, `CLF`, `ApacheAccessLog`, `W3C`, `ELF` |
| Security and enterprise | `CEF`, `Log4jXML` |

A record built with `Log::info(...)` and its siblings is written as `MCP`
unless you call `.format(...)`. Records from the `log` facade use the format
`rlg::init()` picks: logfmt when standard output is a terminal, JSON when it
is a pipe or a file, and JSON whenever `RLG_ENV=production` is set. `tracing`
events are written as `MCP`, or in the format given to `RlgLayer::with_format`
when you use the layer.

Since 0.0.23 the levels, a borrowed record and the 14 formats are also a crate
of their own, [`rlg-core`](https://crates.io/crates/rlg-core): `#![no_std]`
with `alloc`, for targets without the standard library. rlg re-exports the
levels and renders through it, so its API and output do not change.

## Native sinks

**rlg writes to the platform's own log where there is one.**

| Platform | Sink |
| :--- | :--- |
| macOS | `os_log`, through `syslog(3)` |
| Linux | `journald`, through its socket at `/run/systemd/journal/socket` |
| Linux without a running journald | Standard output |
| Everywhere else, including Windows | Standard output |

Setting `RLG_FALLBACK_STDOUT=1` sends records to standard output instead,
and rlg does the same on GitHub Actions. An `io_uring` file sink for Linux is
in the crate behind the `uring` feature, as a scaffold. There is no native
Windows Event Log sink.

## Bridges for log and tracing

**`rlg::init()` registers rlg as the backend for the `log` facade and as the
global `tracing` subscriber**, so `log::info!` and `tracing::info!` calls in
your code and its dependencies go through the same ring buffer. The builder
turns either bridge off and sets a level and a default format:

```rust
use rlg::log_format::LogFormat;
use rlg::log_level::LogLevel;

let _guard = rlg::builder()
    .level(LogLevel::WARN)
    .format(LogFormat::Logfmt)
    .init()
    .expect("rlg is already initialised");
```

`RUST_LOG` sets the level too: rlg reads `RUST_LOG=debug` and
`RUST_LOG=my_crate=debug`, and keeps the most permissive level it finds. With
the `tracing-layer` feature, `RlgLayer` adds rlg to an existing
`tracing_subscriber` stack instead.

## Span context and trace export

**Since 0.0.19, a record emitted inside `tracing` spans carries their
context.** With the `tracing-layer` feature, `RlgLayer` adds the fields of
every span in scope (root first; an inner span wins a clash and the event's
own fields win over all), fields filled in later with `Span::record`, the
innermost span's name as `span`, the path from the root as `span_path`, and
a `trace_id` and `span_id`.

- `RlgLayer::with_span_sink` hands every closed span to an
  `rlg::tracing::SpanSink` as a `SpanRecord`: ids, parent, name, times,
  attributes, kind and status.
- `RlgLayer::with_scrub` runs every record and every closed span's
  attributes through an `rlg::tracing::Scrub`, such as rlg-redact's
  `Redactor`.
- rlg-otlp's `SpanExporter` (its `tracing` feature) posts closed spans to a
  Collector's `/v1/traces` as OTLP/HTTP JSON, without the `opentelemetry`
  crates.
- Since 0.0.20, a root span created with a valid W3C `traceparent` field
  joins that trace, with the remote span as its parent; a malformed value
  starts a new trace.

## Configuration and hot reload

**`Config` loads a TOML file, validates it and creates the log paths it
needs.**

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

Load it with `Config::load(Some("rlg.toml"))`. With the `tokio` feature,
`Config::load_async` loads it without blocking and `Config::hot_reload_async`
polls the file every 250 ms and reloads it, including after an editor's save
that renames a new file over the old one.

The engine does not read its destination from the configuration on its own.
Since 0.0.20, `rlg::engine::set_sink(PlatformSink::from_config(&config))`,
called before the first record, routes records to the first `File` or
`Stdout` destination; a `Network` destination is skipped, and when none
matches the engine keeps the native sink described above. The configured
level applies when you pass the loaded configuration to
`rlg::engine::ENGINE.apply_config`.

## Redacting secrets and personal data

**[rlg-redact](https://crates.io/crates/rlg-redact) scrubs a record before it
is written.** `Redactor::with_defaults()` loads six patterns: card numbers,
JWTs, `Authorization: Bearer` tokens, email addresses, IPv4 addresses and AWS
access key IDs.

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

It scrubs the message and every string attribute, including strings nested in
JSON arrays and objects. Numbers and booleans pass through unchanged. Add your
own patterns with `.with_pattern(...)` and change the marker with
`.marker(...)`.

## Export to OpenTelemetry

**[rlg-otlp](https://crates.io/crates/rlg-otlp) sends records over OTLP/HTTP,
JSON-encoded, to an OpenTelemetry Collector on the same host or in the same
pod.** The Collector then handles TLS, credentials, batching and retries
towards Honeycomb, Datadog, Grafana or any other backend.

```rust
use rlg_otlp::OtlpExporter;

// Defaults to http://localhost:4318/v1/logs
let exporter = OtlpExporter::builder().timeout_secs(10).build();
exporter.export_one(&record)?;
```

The crate carries no TLS stack: it rejects an `https://` endpoint rather than
send records in the clear, caps a collector's response headers at 16 KiB and
times out every request. The default `blocking` feature provides
`OtlpExporter`; the `async` feature adds `AsyncOtlpExporter` on Tokio, and
the `tracing` feature adds `SpanExporter` for spans.

## Logs for AI agents over MCP

**[rlg-mcp](https://crates.io/crates/rlg-mcp) is a Model Context Protocol
server that gives an AI agent read access to log files.** It offers four
tools:

| Tool | Returns |
| :--- | :--- |
| `tail_log` | The last records of a file |
| `tail_logs_glob` | The last records across every file matching a glob |
| `filter_log` | Records at or above a level, or from one component, in any format |
| `summarize_errors` | A count of ERROR-and-above records per component |

It also offers a `triage_error_spike` prompt, the level ladder as a resource
(`rlg://log-levels`) and a resource template for tailing a file. It serves
stdio by default, or streamable HTTP and the older HTTP+SSE transport with
`--transport`. Install it with `cargo install rlg-mcp`, or run the container
image `ghcr.io/sebastienrousseau/rlg-mcp`; it is listed in the MCP registry as
`io.github.sebastienrousseau/rlg-mcp`.

Since 0.0.21 it reads files only under a root: `--root <dir>`, else the
`RLG_MCP_ROOT` environment variable, else the current directory with a
warning. A path or glob that resolves outside the root, through `..`, an
absolute path or a symlink, is refused. Point your MCP client at the
`rlg-mcp` command and pass the root; `--root` becomes required from the first release on or
after 2027-02-26:

```json
{ "mcpServers": { "rlg": { "command": "rlg-mcp", "args": ["--root", "/var/log/app"] } } }
```

## Command-line tools

**Two binaries work on log files from the shell.** `rlg` (from the
`rlg-cli` crate) filters records and converts them to any of the 14 formats;
`rlg-report` summarises a file.

```bash
rlg --min-level error --format ecs app.log   # errors and worse, as ECS
rlg --component db --attr user_id=42 app.log # one component, one attribute
rlg-report app.log                           # counts, top messages, latency
```

`rlg-report` counts records by level and component, ranks the most frequent
messages and, when records carry a `latency_ms` or `http.latency_ms`
attribute, prints p50, p95, p99 and maximum latency. `--format json` prints
the same digest as JSON.

Both read one record per line in the JSON shape of rlg's `Log` type: the
fields `session_id`, `time`, `level`, `component`, `description`, `format`
and `attributes`. As of 0.0.23 that is still not the shape rlg's `JSON` and
`NDJSON` formats write, so they cannot read those formats' output back.

Both binaries print their own manual page (`--manpage`) and shell
completions (`--completions`), and every GitHub release has them prebuilt,
with `rlg-mcp`, for macOS, Linux and Windows.

## Access logs for tower services

**[rlg-tower](https://crates.io/crates/rlg-tower) is a `tower::Layer` that
writes one record per response** for axum, hyper and other `tower` services,
with the method, path and status in the message. It can copy a request
header such as `traceparent` into the record's `trace_id`: since 0.0.21 the
header is kept only when it is a valid W3C `traceparent` (its trace id is
taken) or a plain id of 1 to 128 characters from `[A-Za-z0-9._:-]`, such as
a UUID; anything else is dropped.

## Testing log output

**[rlg-test](https://crates.io/crates/rlg-test) captures records in a test**
and asserts on their level, message, component, attributes and count:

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

**[rlg-wasm](https://crates.io/crates/rlg-wasm) wraps rlg with
`wasm-bindgen`** for browsers, Deno, Bun and Cloudflare Workers. Build it with
`wasm-pack build crates/rlg-wasm --target web --release`. A WASI 0.2
component interface is in the crate as a scaffold. It is published on
crates.io; it is not on npm.

## Process enrichment

**[rlg-ebpf](https://crates.io/crates/rlg-ebpf) adds host context to a
record.** `ProcessEnricher` attaches the process ID, and on Unix the thread
and user IDs. The eBPF enricher that would add kernel context on Linux is a
scaffold.

## Signed releases

**Each release is built and published by CI.** The crates go to crates.io
through Trusted Publishing; the GitHub release carries prebuilt binaries for
five targets with a `SHA256SUMS` file, and SPDX and CycloneDX bills of
materials, each signed keyless with Sigstore. Release tags are signed with
the maintainer's SSH key. The [security page](/security/#verifying-a-release)
shows how to check them.
