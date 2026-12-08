---
name: "rlg"
short_name: "rlg"
title: "Changelog: rlg releases up to 0.0.23 | rlg"
description: "What changed in rlg's recent releases, from the smaller dependency tree in 0.0.13 to a no_std core in 0.0.23."
keywords: "rlg changelog, rlg releases, rlg 0.0.23, rlg 0.0.22, rlg 0.0.21, rlg 0.0.20, rlg 0.0.19"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
translation_key: "changelog"
schema: "page"
changefreq: "monthly"
eyebrow: "Changelog"
headline: "rlg releases up to 28 November 2026"
lead: "The recent releases, summarised from the project's CHANGELOG.md, dated by their GitHub releases."
---
## 0.0.23, 28 November 2026

- New crate `rlg-core`: `LogLevel`, a borrowed `Record` and the 14 formats
  in `#![no_std]` + `alloc`, building for bare-metal targets. rlg re-exports
  the levels and renders through it; no API or output change.
- CI adds spelling, REUSE licensing and per-feature builds.
- The breaking milestone moves to 0.0.24.

## 0.0.22, 28 November 2026

- Documentation and compliance fixes across the workspace; no API or
  behaviour change from 0.0.21.
- The breaking milestone planned for this release moves to 0.0.23.
  `rlg-mcp` without `--root` stays deprecated, with a warning, and
  becomes an error from the first release on or after 2027-02-26.
- rustlogs.com joins the release family and ships as 0.0.22 with it.

## 0.0.21, 28 November 2026

A security release; nothing in the public API changes.

- **`rlg-mcp` reads log files only under a root** (`--root` or
  `RLG_MCP_ROOT`, else the current directory with a warning), with bounded
  reads. **Behaviour change:** an absolute path outside the current
  directory is refused unless `--root` covers it.
- **No field can forge a record:** every text format escapes control
  characters and its own delimiters, and JSON escapes DEL and C1 controls.
  Output that held such characters reads differently.
- journald values with line breaks use the binary field form, and
  `SYSLOG_IDENTIFIER` is the program name.
- `rlg-otlp` validates endpoint URLs and percent-decodes
  `OTEL_EXPORTER_OTLP_[TRACES_]HEADERS`.
- Log files are created `0640` and directories `0750`; `Config`'s `Debug`
  hides `env_vars` values; `rlg-tower` logs only well-formed trace headers.
- The `rlg-mcp` container image is signed with cosign and carries
  provenance and an SBOM; a fifth fuzz target, `render_one_line`, covers
  rendering, and `docs/THREAT-MODEL.md` names every trust boundary.

## 0.0.20, 27 November 2026

- A root span with a valid W3C `traceparent` field joins that trace.
- `rlg::engine::set_sink` chooses the engine's sink in code before the
  first record.
- A default-on `config` feature holds file and environment loading.
  **Breaking** for `default-features = false` users, who now opt in to it.
- `caller` names the event's call site for records from `RlgLayer`, and
  absolute paths are cut to start at the crate directory.
- `rlg-mcp`'s SSE transport refuses a message over 1 MiB.

## 0.0.19, 27 November 2026

- `RlgLayer` carries span context: span fields, `span`, `span_path`,
  `trace_id` and `span_id`.
- `RlgLayer::with_scrub` and `RlgLayer::with_span_sink` add scrub and
  span-export hooks; `rlg-otlp` exports spans to `/v1/traces` and
  `rlg-redact` scrubs the `tracing` path, both behind a `tracing` feature.
- **Breaking:** `RlgLayer` is no longer `Copy`.
- rmcp 3.12 (RUSTSEC-2026-0462), chrono removed (RUSTSEC-2026-0543) and
  rustix 1.1.6 (RUSTSEC-2026-0486).

## 0.0.18, 6 November 2026

- **Breaking:** `rlg::commons` is removed; depend on `euxis-commons`
  directly.
- `rlg-mcp`'s HTTP transports check Host and Origin, accept only JSON
  messages, cap open sessions and cap stdin lines.

## 0.0.17, 6 November 2026

- euxis-commons 0.0.7 moves to toml 1.0, so builds compile one copy of
  `toml` instead of two.

## 0.0.16, 1 November 2026

- **Breaking:** the minimum supported Rust version is 1.89.0, for every
  crate.
- The `rlg` API documentation at doc.rustlogs.com lists the library again,
  and its pages carry canonical links and a sitemap.
- tokio 1.54 is required (RUSTSEC-2026-0386).

## 0.0.15, 11 October 2026

- Release bills of materials are signed with cosign 3, as one Sigstore bundle
  per file in place of separate `.sig` and `.crt` files.
- `make verify-release` now stops at the first bill of materials that fails
  verification.
- Dependency and CI updates.

## 0.0.14, 1 October 2026

- **Memory safety, macOS:** the `os_log` sink declared the variadic
  `syslog(3)` with a fixed argument list, so on Apple Silicon it could read a
  stale stack word as the message pointer. Present since 0.0.9; fixed.
- `fire()` costs about half as much per thread with eight threads logging at
  once, and no longer builds the `caller` attribute on the calling thread.
  **Breaking** for code that builds a `LogEvent` literal.
- **Breaking** (`rlg-otlp`): the blocking exporter uses the crate's own
  HTTP/1.1 client and no longer depends on `ureq`.
- The count of dropped events is now exact when the buffer is full.

## 0.0.13, 1 October 2026

- `rlg-mcp` moves to the official MCP SDK and serves stdio, streamable HTTP
  and HTTP+SSE.
- `rlg` and `rlg-report` print shell completions and manual pages, and
  `make install` installs them.
- `fire()` is about 40% cheaper on the calling thread, with byte-identical
  output.
- **Breaking** (`rlg-otlp`): it sends plain OTLP/HTTP to a local
  OpenTelemetry Collector and rejects `https://` endpoints; the `grpc`
  feature, a scaffold, is removed.
- 82 crates leave the dependency tree, including `reqwest`, `tonic` and
  `notify`; configuration hot reload now polls the file.
- `rlg` compiles on Windows again, and CI checks it there.

## 0.0.12, 26 August 2026

- Builds on targets without 64-bit atomics.
- Crates are published through crates.io Trusted Publishing.
- `rlg-mcp` gains its prompt, its resources and the `tail_logs_glob` tool.
- Patches RUSTSEC-2026-0204.

## Where is the full history?

Every change is in
[CHANGELOG.md](https://github.com/sebastienrousseau/rlg/blob/main/CHANGELOG.md),
and the releases are on
[GitHub](https://github.com/sebastienrousseau/rlg/releases) and
[crates.io](https://crates.io/crates/rlg/versions).
