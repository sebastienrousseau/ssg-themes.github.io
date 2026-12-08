---
title: "Security: untrusted XML and signed releases | camt053"
description: "How camt053 handles untrusted bank XML, how its releases are signed and attested, how it is fuzzed, and how to report a vulnerability in it."
keywords: "camt053 security, defusedxml, XXE, signed releases, SLSA provenance, SBOM, vulnerability report"
author: "Sebastien Rousseau"
date: "2026-12-08"
layout: "page"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
url: "https://example.com/camt053/security/"
permalink: "https://example.com/camt053/security/"
name: "camt053"
short_name: "camt053"
schema: "page"
changefreq: "monthly"
news_publication_date: "2026-12-08"
eyebrow: "Security"
headline: "Security: untrusted XML and signed releases"
subtitle: "Untrusted XML in, signed and attested releases out."
last_reviewed: "2026-12-08"
banner_alt: "camt053 logo"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
---
## Untrusted input

camt053 is the entry point for untrusted XML from banks for every member
of the suite. Parsing uses `defusedxml`, which neutralises XXE and
billion-laughs attacks. A pre-flight guard enforces a byte cap and refuses
inline DOCTYPE and ENTITY declarations, the REST API caps request bodies,
and output paths are traversal-checked. The optional `lxml` fast path uses
a hardened parser: no entity expansion, no DTD loading, no network.

## Releases

Releases are published to PyPI by Trusted Publishing from a signed tag,
with SLSA build provenance, PEP 740 attestations, sigstore signatures, and
CycloneDX and SPDX SBOMs.

## Testing

The parser is fuzzed by ClusterFuzzLite on every code change. The test
suite holds 100% line and branch coverage, and the code is type-checked
with mypy in strict mode. The project holds the
[OpenSSF Best Practices](https://www.bestpractices.dev/projects/13373)
passing badge.

## Reporting a vulnerability

Report a vulnerability privately through
[GitHub security advisories](https://github.com/sebastienrousseau/camt053/security/advisories/new),
as described in the project's
[security policy](https://github.com/sebastienrousseau/camt053/security/policy).
