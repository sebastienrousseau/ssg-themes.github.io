<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Policies and stability

## Versioning

Releases follow [AGENTS.md](../AGENTS.md) section 3: each one adds 0.0.1. A
release is a signed tag `v<version>` on `main`, made from the single
`feat/v<version>` pull request. A theme has its own `version` in `theme.json`.

## Minimum generator

Each theme states the oldest `ssg` it builds with, in `min_ssg_version` of its
`theme.json`. It runs from 0.0.50 to 0.0.77. The gallery itself is built and
tested with one version only, the one in `.github/ssg-version`. A daily
workflow runs every gate against a new release before that file changes.

## Addresses

A published address keeps working. When a page or theme is renamed or retired,
the old address answers with a permanent redirect to the closest page.

## Dependencies

- The build and the static gates use the Python standard library only.
- The browser tests pin Playwright and axe in
  `tests/responsive/package-lock.json`, with integrity hashes.
- GitHub Actions are pinned to a commit, and Wrangler to an exact version.
- Dependabot proposes updates, which go through the same gates.
- A new dependency needs the maintainer's approval first.

## What may change

Class names, template variables and markup may change in any release. The
changelog lists changes that affect a copied theme.
