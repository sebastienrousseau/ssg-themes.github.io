---
name: "hsh"
short_name: "hsh"
title: "Changelog: hsh releases up to 0.0.14 | hsh"
description: "What changed in hsh's recent releases, from the 0.0.9 rewrite and the FIPS backend in 0.0.10 to 0.0.14, the first full publish since."
keywords: "hsh changelog, hsh releases, hsh 0.0.14, hsh 0.0.13, hsh 0.0.10, hsh 0.0.9"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Changelog"
headline: "hsh releases up to 26 November 2026"
lead: "The recent releases, summarised from the project's CHANGELOG.md, dated by crates.io and GitHub."
---
## 0.0.14, 26 November 2026

- All five crates are on crates.io at 0.0.14 (`hsh`, `hsh-cli`, `hsh-kms`,
  `hsh-digest`, `hsh-backend-awslc`): the first complete publish since
  0.0.10. `hsh-backend-awslc` gained the crates.io trusted publisher it
  lacked, where publishing had stopped since 0.0.12.
- The release workflow's crates.io step can be re-run after a partial
  publish, and the release binary's attestation artefact carries the
  version in its name again.
- The code is 0.0.13's apart from these release fixes.

## 0.0.13, 26 November 2026 (partly published)

- Every crate needs Rust 1.89 (the libraries declared 1.75 and `hsh-cli`
  1.88).
- The hash half of the RustCrypto update: `sha2` 0.11, `sha3` 0.12,
  `digest` 0.11, `hmac` 0.13 and `pbkdf2` 0.13. Digest, PBKDF2 and pepper
  outputs are unchanged, checked by known-answer tests on both stacks.
- Only `hsh-kms` and `hsh-digest` reached crates.io at 0.0.13.

## 0.0.12, 11 October 2026 (partly published)

- Dependency and CI updates.
- The release workflow failed: `hsh-kms` and `hsh-digest` reached crates.io
  at 0.0.12, while `hsh`, `hsh-cli` and `hsh-backend-awslc` stayed at 0.0.10,
  and the GitHub release has no files attached.

## 0.0.11 (not released)

- Records a planned move to the next RustCrypto releases, deferred until
  `argon2` 0.6 is stable. There is no 0.0.11 tag or crates.io release.

## 0.0.10, 27 May 2026

- The `fips` feature now routes PBKDF2 through the AWS-LC FIPS module, by way
  of the new `hsh-backend-awslc` crate, and `Policy::fips_140_pbkdf2()` can
  hash in such a build. Without the feature, a FIPS policy still refuses.
- A CI job builds and tests the `fips` feature.
- CI and dependency updates, and workflow permission and pinning fixes from
  OpenSSF Scorecard.

## 0.0.9, 24 May 2026

- The rewrite: `Policy`, `PolicyBuilder`, `api::hash` and
  `api::verify_and_upgrade`, with rehash on login, PHC strings, the bcrypt
  72-byte rail, the pepper in `hsh-kms`, the FIPS contract, `hsh-digest` and
  the `hsh` command in `hsh-cli`.
- The old API stays behind the deprecated `compat-v0_0_x` feature.

## Where is the full history?

Every change is in
[CHANGELOG.md](https://github.com/sebastienrousseau/hsh/blob/main/CHANGELOG.md),
and the releases are on
[GitHub](https://github.com/sebastienrousseau/hsh/releases) and
[crates.io](https://crates.io/crates/hsh/versions).
