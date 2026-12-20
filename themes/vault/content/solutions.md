---
layout: "page"
title: "Solutions and their stated limits | Example Vault"
description: "What each of the six building blocks of Example Vault does today, from post-quantum algorithms to field encryption, and what it does not do."
eyebrow: "For banks · Solutions"
headline: "What it does today, and what it does not."
lead: "Six building blocks, each with its limits stated next to it."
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

<div class="grid-2x2">
<a class="solution-nav-card" href="#post-quantum"><span class="solution-num font-mono">01</span> Post-quantum cryptography</a>
<a class="solution-nav-card" href="#caas-server"><span class="solution-num font-mono">02</span> Self-hosted service</a>
<a class="solution-nav-card" href="#multi-cloud-kms"><span class="solution-num font-mono">03</span> Key-management interface</a>
<a class="solution-nav-card" href="#field-encryption"><span class="solution-num font-mono">04</span> Field encryption</a>
<a class="solution-nav-card" href="#edge-wasm"><span class="solution-num font-mono">05</span> Edge runtimes</a>
<a class="solution-nav-card" href="#governance-ai"><span class="solution-num font-mono">06</span> CBOM, LSP and MCP</a>
</div>
<hr class="section-divider">
<section class="solution-detail-section" id="post-quantum">
<div class="solution-header">
<span class="solution-badge font-mono">01</span>
<h2>Post-quantum cryptography</h2>
</div>
<p>ML-KEM key encapsulation, ML-DSA and SLH-DSA signatures, and hybrid X25519 + ML-KEM key establishment.</p>
<p><strong>Limit:</strong> Not a validated cryptographic module.</p>
</section>
<hr class="section-divider">
<section class="solution-detail-section" id="caas-server">
<div class="solution-header">
<span class="solution-badge font-mono">02</span>
<h2>Self-hosted service</h2>
</div>
<p>The core library over HTTP inside your own network, with authentication, rate limiting and an audit log.</p>
<p><strong>Limit:</strong> No published throughput figures: measure on your own hardware.</p>
</section>
<hr class="section-divider">
<section class="solution-detail-section" id="multi-cloud-kms">
<div class="solution-header">
<span class="solution-badge font-mono">03</span>
<h2>Key-management interface</h2>
</div>
<p>One provider interface for cloud key-management services, a secrets manager and a local provider.</p>
<p><strong>Limit:</strong> No hardware security module integration in the sample.</p>
</section>
<hr class="section-divider">
<section class="solution-detail-section" id="field-encryption">
<div class="solution-header">
<span class="solution-badge font-mono">04</span>
<h2>Field encryption</h2>
</div>
<p>ORM extensions encrypt chosen columns before they are written.</p>
<p><strong>Limit:</strong> Encrypted fields cannot be searched by value.</p>
</section>
<hr class="section-divider">
<section class="solution-detail-section" id="edge-wasm">
<div class="solution-header">
<span class="solution-badge font-mono">05</span>
<h2>Edge runtimes</h2>
</div>
<p>An adapter for edge runtimes and browsers through the Web Crypto API.</p>
<p><strong>Limit:</strong> Some algorithms need a newer runtime.</p>
</section>
<hr class="section-divider">
<section class="solution-detail-section" id="governance-ai">
<div class="solution-header">
<span class="solution-badge font-mono">06</span>
<h2>CBOM, LSP and MCP</h2>
</div>
<p>Cryptographic bills of materials from source, editor diagnostics and an MCP server for AI agents.</p>
<p><strong>Limit:</strong> A CBOM is an inventory, not a compliance verdict.</p>
</section>
