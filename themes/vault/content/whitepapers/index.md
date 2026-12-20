---
layout: "page"
title: "White papers and engineering notes | Example Vault"
description: "Threat models, migration planning and architecture notes from the Example Vault maintainers."
eyebrow: "For banks · White papers"
headline: "White papers"
lead: "Threat models, migration planning and architecture notes."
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

<section class="newsroom papers">
<div class="books-shelf">
<article class="book book-no-cover" id="quantum-safe-payments">
<div class="book-body">
<p class="book-eyebrow">INDUSTRY PAPER</p>
<h2 class="book-title"><a href="/whitepapers/quantum-safe-payments/">Quantum-safe payments</a></h2>
<p class="book-meta"><time datetime="2026-01-15">January 2026</time> · The maintainers</p>
<p class="book-meta book-meta-faint">English · HTML · Sample paper</p>
<p class="book-excerpt">Why payment systems that rely on long-lived keys should plan their post-quantum migration now.</p>
<p class="book-actions"><a class="pill primary no-chev" href="/whitepapers/quantum-safe-payments/">Read the paper</a></p>
</div>
</article>
<article class="book book-no-cover" id="sovereign-caas">
<div class="book-body">
<p class="book-eyebrow">ARCHITECTURE BLUEPRINT</p>
<h2 class="book-title"><a href="/whitepapers/sovereign-caas/">Sovereign cryptography as a service</a></h2>
<p class="book-meta"><time datetime="2026-01-15">January 2026</time> · The maintainers</p>
<p class="book-meta book-meta-faint">English · HTML · Sample paper</p>
<p class="book-excerpt">Running the service inside a private network so key custody stays in-house.</p>
<p class="book-actions"><a class="pill primary no-chev" href="/whitepapers/sovereign-caas/">Read the paper</a></p>
</div>
</article>
<article class="book book-no-cover" id="migration-horizon">
<div class="book-body">
<p class="book-eyebrow">STRATEGY NOTE</p>
<h2 class="book-title"><a href="/whitepapers/migration-horizon/">The post-quantum migration horizon</a></h2>
<p class="book-meta"><time datetime="2026-01-15">January 2026</time> · The maintainers</p>
<p class="book-meta book-meta-faint">English · HTML · Sample paper</p>
<p class="book-excerpt">Published migration timelines and how to sequence the work against them.</p>
<p class="book-actions"><a class="pill primary no-chev" href="/whitepapers/migration-horizon/">Read the paper</a></p>
</div>
</article>
<article class="book book-no-cover" id="hndl-threat-model">
<div class="book-body">
<p class="book-eyebrow">THREAT MODEL</p>
<h2 class="book-title"><a href="/whitepapers/hndl-threat-model/">Harvest now, decrypt later</a></h2>
<p class="book-meta"><time datetime="2026-01-15">January 2026</time> · The maintainers</p>
<p class="book-meta book-meta-faint">English · HTML · Sample paper</p>
<p class="book-excerpt">A threat model for recorded traffic and the hybrid key establishment that counters it.</p>
<p class="book-actions"><a class="pill primary no-chev" href="/whitepapers/hndl-threat-model/">Read the paper</a></p>
</div>
</article>
<article class="book book-no-cover" id="database-encryption">
<div class="book-body">
<p class="book-eyebrow">ENGINEERING GUIDE</p>
<h2 class="book-title"><a href="/whitepapers/database-encryption/">Field-level database encryption</a></h2>
<p class="book-meta"><time datetime="2026-01-15">January 2026</time> · The maintainers</p>
<p class="book-meta book-meta-faint">English · HTML · Sample paper</p>
<p class="book-excerpt">Encrypting chosen columns before they are written, and what that costs in queries.</p>
<p class="book-actions"><a class="pill primary no-chev" href="/whitepapers/database-encryption/">Read the paper</a></p>
</div>
</article>
<article class="book book-no-cover" id="dora-cbom-manual">
<div class="book-body">
<p class="book-eyebrow">OPERATIONS MANUAL</p>
<h2 class="book-title"><a href="/whitepapers/dora-cbom-manual/">Cryptographic inventories for operational resilience</a></h2>
<p class="book-meta"><time datetime="2026-01-15">January 2026</time> · The maintainers</p>
<p class="book-meta book-meta-faint">English · HTML · Sample paper</p>
<p class="book-excerpt">Using a cryptographic bill of materials as the evidence an operational-resilience review asks for.</p>
<p class="book-actions"><a class="pill primary no-chev" href="/whitepapers/dora-cbom-manual/">Read the paper</a></p>
</div>
</article>
<article class="book book-no-cover" id="interbank-rails">
<div class="book-body">
<p class="book-eyebrow">ARCHITECTURE NOTE</p>
<h2 class="book-title"><a href="/whitepapers/interbank-rails/">Signatures on interbank messages</a></h2>
<p class="book-meta"><time datetime="2026-01-15">January 2026</time> · The maintainers</p>
<p class="book-meta book-meta-faint">English · HTML · Sample paper</p>
<p class="book-excerpt">Where post-quantum signatures fit on ISO 20022 payment messages.</p>
<p class="book-actions"><a class="pill primary no-chev" href="/whitepapers/interbank-rails/">Read the paper</a></p>
</div>
</article>
<article class="book book-no-cover" id="performance-method">
<div class="book-body">
<p class="book-eyebrow">METHOD NOTE</p>
<h2 class="book-title"><a href="/whitepapers/performance-method/">Measuring performance honestly</a></h2>
<p class="book-meta"><time datetime="2026-01-15">January 2026</time> · The maintainers</p>
<p class="book-meta book-meta-faint">English · HTML · Sample paper</p>
<p class="book-excerpt">How to benchmark the service on your own hardware, and why this site publishes no figures.</p>
<p class="book-actions"><a class="pill primary no-chev" href="/whitepapers/performance-method/">Read the paper</a></p>
</div>
</article>
</div>
</section>
