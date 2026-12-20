---
layout: "page"
title: "Quantum-safe payments | Example Vault"
description: "Why payment systems that rely on long-lived keys should plan their post-quantum migration now."
eyebrow: "White papers · Industry paper"
headline: "Quantum-safe payments"
lead: "Why payment systems that rely on long-lived keys should plan their post-quantum migration now."
author: "SSG Theme Suite"
language: "en-GB"
date: "2026-01-15"
version: "1.0.0"
name: "Example Vault"
brand_name: "Example Vault"
docs_url: "https://example.com/docs/"
repo_url: "https://example.com/source/"
security_policy_url: "https://example.com/security/"
form_origin: "https://example.com"
org_id: "https://example.com/#organization"
footer_packages_label: "The packages"
footer_sdks_label: "The language SDKs"
footer_docs_label: "API reference"
footer_source_label: "Source code"
licence_note: "Sample content under the MIT licence."
footer_independence: "Example Vault is sample content for the Vault theme. It describes no real product, and nothing here is a validated cryptographic module."
jsonld_site: "\u007B\"@type\": \"Organization\", \"@id\": \"https://example.com/#organization\", \"name\": \"Example Co\", \"url\": \"https://example.com/\"\u007D, \u007B\"@type\": \"SoftwareApplication\", \"@id\": \"https://example.com/#software\", \"name\": \"Example Vault\", \"applicationCategory\": \"DeveloperApplication\", \"operatingSystem\": \"Linux, macOS, Windows\", \"offers\": \u007B\"@type\": \"Offer\", \"name\": \"Open source (MIT)\", \"price\": \"0\", \"priceCurrency\": \"USD\"\u007D, \"description\": \"Sample self-hosted cryptography service: post-quantum key encapsulation and signatures, a REST service, a key-management interface and field encryption.\", \"softwareVersion\": \"1.0.0\", \"license\": \"https://spdx.org/licenses/MIT.html\", \"publisher\": \u007B\"@id\": \"https://example.com/#organization\"\u007D\u007D"
nav_developers_html: '<p class="panel-heading">Packages</p> <ul class="panel-grid"> <li><a class="panel-item" href="/ecosystem/#core-library"><span class="panel-icon badge-blue" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="10" rx="2" /><path d="M8 11V8a4 4 0 0 1 8 0v3" /></svg></span><span class="panel-text"><span class="panel-title">Core library</span><span class="panel-desc">ML-KEM, ML-DSA, SLH-DSA, HPKE and classical primitives.</span></span></a></li> <li><a class="panel-item" href="/ecosystem/#service"><span class="panel-icon badge-green" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="7" rx="2" /><rect x="3" y="13" width="18" height="7" rx="2" /><path d="M7 7.5h.01M7 16.5h.01" /></svg></span><span class="panel-text"><span class="panel-title">Service</span><span class="panel-desc">Self-hosted REST service over the core library.</span></span></a></li> <li><a class="panel-item" href="/ecosystem/#cli"><span class="panel-icon badge-gold" aria-hidden="true"><svg viewBox="0 0 24 24"><polyline points="4 17 10 11 4 5" /><line x1="12" y1="19" x2="20" y2="19" /></svg></span><span class="panel-text"><span class="panel-title">Command line</span><span class="panel-desc">Subcommands for scripts and CI, plus an interactive menu.</span></span></a></li> <li><a class="panel-item" href="/ecosystem/#mcp-server"><span class="panel-icon badge-clay" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3" /><path d="M12 3v3M12 18v3M3 12h3M18 12h3" /></svg></span><span class="panel-text"><span class="panel-title">MCP server</span><span class="panel-desc">Model Context Protocol server over stdio for AI agents.</span></span></a></li> <li><a class="panel-item" href="/ecosystem/#language-server"><span class="panel-icon badge-burgundy" aria-hidden="true"><svg viewBox="0 0 24 24"><polyline points="16 18 22 12 16 6" /><polyline points="8 6 2 12 8 18" /></svg></span><span class="panel-text"><span class="panel-title">Language server</span><span class="panel-desc">Flags weak and quantum-vulnerable cryptography in editors.</span></span></a></li> <li><a class="panel-item" href="/ecosystem/#typescript-client"><span class="panel-icon badge-blue" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" /><polyline points="14 2 14 8 20 8" /></svg></span><span class="panel-text"><span class="panel-title">TypeScript client</span><span class="panel-desc">Zero-dependency fetch client for the service.</span></span></a></li> </ul> <p class="panel-heading">Language SDKs</p> <ul class="panel-grid panel-grid-compact"> <li><a class="panel-item" href="/sdks/"><span class="panel-text"><span class="panel-title">All language SDKs</span><span class="panel-desc">Thin async-first clients for the service.</span></span></a></li> <li><a class="panel-item" href="/sdks/java/"><span class="panel-text"><span class="panel-title">Java</span><span class="panel-desc">Maven package</span></span></a></li> <li><a class="panel-item" href="/sdks/rust/"><span class="panel-text"><span class="panel-title">Rust</span><span class="panel-desc">Rust crate</span></span></a></li> <li><a class="panel-item" href="/sdks/go/"><span class="panel-text"><span class="panel-title">Go</span><span class="panel-desc">Go module</span></span></a></li> <li><a class="panel-item" href="/sdks/cpp/"><span class="panel-text"><span class="panel-title">C++</span><span class="panel-desc">CMake package</span></span></a></li> <li><a class="panel-item" href="/sdks/dotnet/"><span class="panel-text"><span class="panel-title">.NET</span><span class="panel-desc">NuGet package</span></span></a></li> <li><a class="panel-item" href="/sdks/python/"><span class="panel-text"><span class="panel-title">Python</span><span class="panel-desc">Python package</span></span></a></li> </ul>'
---

<!-- SPDX-License-Identifier: MIT -->

<div class="whitepaper-doc-header">
<div class="book-meta">Published January 2026 · The maintainers</div>
<div class="whitepaper-doc-meta font-mono">
<span>Document ID: SAMPLE-001</span>
<span>Type: Industry paper</span>
</div>
</div>
<div class="whitepaper-doc-abstract">
<h2>Abstract</h2>
<p>Payment systems keep some keys for a decade or more: certificate authority roots, issuer keys and firmware-signing keys. A key that must still be trusted when a cryptographically relevant quantum computer exists has to be replaced before that day, not after. Sample paper for the Vault theme: the standards it cites are real, Example Vault is not.</p>
</div>
<div class="research-toc-box">
<h2>Contents</h2>
<ol>
<li><a href="#context">1. Context</a></li>
<li><a href="#approach">2. Approach</a></li>
<li><a href="#takeaways">3. Takeaways</a></li>
</ol>
</div>
<hr class="section-divider">
<section id="context" class="research-section">
<h2>1. Context</h2>
<p class="lead-text">Card, account and interbank systems rely on RSA and elliptic-curve signatures and key agreement, which Shor's algorithm breaks. Symmetric ciphers such as AES are only weakened, and AES-256 keeps an ample margin.</p>
<p>Replacing a root key in a payment network takes years: new keys must reach terminals, cards, gateways and partners, often through certification cycles. That lead time, not the arrival date of a quantum computer, sets the deadline.</p>
</section>
<hr class="section-divider">
<section id="approach" class="research-section">
<h2>2. Approach</h2>
<p>List every asymmetric key with its owner, algorithm and the date until which it must stay trusted. Keys whose trust period runs past the migration dates in the <a href="/whitepapers/migration-horizon/">migration horizon note</a> come first.</p>
<p>For key establishment, adopt hybrid X25519 + ML-KEM so a flaw in either algorithm alone does not expose traffic. For signatures, plan ML-DSA (FIPS 204) alongside the classical algorithm until every verifier understands it.</p>
<p>Limit: this paper does not cover card-scheme or regulator requirements, which each network publishes for itself.</p>
</section>
<hr class="section-divider">
<section id="takeaways" class="research-section">
<h2>3. Takeaways</h2>
<ul>
<li>Rank keys by how long they must stay trusted, not by how many systems use them.</li>
<li>Start with the keys that take longest to roll out, such as roots and firmware signing.</li>
<li>Leave AES-256 in place; spend the effort on RSA and elliptic-curve keys.</li>
</ul>
</section>
<p class="whitepaper-citation">Cite as: The maintainers, &ldquo;Quantum-safe payments&rdquo;, Example Vault white papers, 2026.</p>
<p>Back to <a href="/whitepapers/">all white papers</a>.</p>
