---
form_origin: "https://example.com"
layout: index
title: "Voxt | Disposable AI dev environment template for SSG"
description: "Introduce a disposable developer environment with a terminal preview and a quick start for engineers and AI tool builders."
eyebrow: "Dev Tools & AI Showcase"
author: "SSG Theme Suite"
name: Voxt
headline: "Portable, disposable AI developer environments"
lead: "Dev containers with a four-pane TMUX IDE, stdio Model Context Protocol (MCP) agents, paired Git worktrees and dotfiles baked in at build time."
language: en-GB
logo_alt: "Voxt container environment logo"
light_trace_alt: "Circular blue and magenta light trails drawn against a black field"
lang_code: "EN"
lang_change: "Change language"
date: 2026-08-29
news_publication_date: 2026-08-29
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
locale_path: "/voxt/"
base_path: "/voxt/"
en_current: ' aria-current="true"'
fr_current: ""
label_home: "Voxt home"
label_menu: "Menu"
label_menu_toggle: "Toggle navigation menu"
label_nav: "Main navigation"
label_langs: "Language"
label_github: "View Voxt on GitHub"
label_suite: "Hyperbox Suite"
label_docs: "Documentation"
label_security_model: "Security Model"
label_security_policy: "Security Policy"
label_contributing: "Contributing"
label_made_with: "Made with SSG"
nav_overview: "Overview"
nav_features: "Features"
nav_ai_ide: "AI IDE"
nav_suite: "Suite"
nav_security: "Security"
nav_faq: "FAQ"
cta_primary: "Get Started"
translation_key: "home"
label_skip: "Skip to main content"
footer_desc: "Portable, disposable AI developer environments from the Hyperbox suite."
footer_copy: "Dual-licensed under Apache 2.0 and MIT."
footer_credit: "Made in London. Built with"
label_and: "and"
pill_tag: "New"
pill_text: "v0.0.4 release · TMUX IDE · MCP agent · worktrees"
cta_quickstart: "Quick start"
cta_github: "Star on GitHub"
label_ide_preview: "Preview of the four-pane TMUX IDE"
label_editor: "Neovim code editor"
label_terminal: "Integrated terminal"
label_agent: "AI agent panel"
---

<section id="overview" class="section">
  <div class="container text-center">
    <h2 class="section-title">Engineered for Autonomous AI Agents & Developers</h2>
    <p class="section-desc">A unified container runtime that eliminates context friction between human developers and terminal AI coding agents.</p>
    <div class="grid-2x2" id="features">
      <div class="card">
        <h3>4-Pane TMUX IDE (Prefix + i)</h3>
        <p>Pre-configured VS Code style terminal multiplexer grid with Project Explorer, Neovim LSP, bash CLI, and AI Agent pane.</p>
      </div>
      <div class="card">
        <h3>Parallel AI Task Worktrees (muxtree)</h3>
        <p>Automate isolated Git worktrees paired with separate TMUX sessions for concurrent multi-agent and human feature branches.</p>
      </div>
      <div class="card">
        <h3>Model Context Protocol (MCP)</h3>
        <p>Native JSON-RPC 2.0 stdio server enabling Claude Code, Cursor, and Aider to execute sandbox queries and diagnostics directly.</p>
      </div>
      <div class="card">
        <h3>High-Speed Context Packer (ai-pack)</h3>
        <p>Format entire repository codebases into token-efficient XML or Markdown prompt contexts with zero external dependencies.</p>
      </div>
    </div>
  </div>
</section>

<section id="quickstart" class="section">
  <div class="container narrow">
    <h2 class="section-title text-center">Quick Start in 30 Seconds</h2>
    <p class="section-desc text-center">Disposable developer environment running anywhere Docker or Podman runs.</p>
    <pre><code>&#35; 1. Clone the repository
git clone https://github.com/sebastienrousseau/voxt.git
cd voxt

&#35; 2. Build and launch 4-pane TMUX IDE
make up

&#35; 3. Mobile WebTTY (port 7681) &amp; Mosh roaming
make web
make mosh</code></pre>
  </div>
</section>

<section id="suite" class="section">
  <div class="container">
    <h2 class="section-title text-center">Unified Multi-Language Suite</h2>
    <p class="section-desc text-center">Every container shares an identical security baseline, TMUX shortcuts, and MCP interfaces.</p>
    <div class="table-responsive">
      <table>
        <thead>
          <tr>
            <th scope="col">Container</th>
            <th scope="col">Language Stack</th>
            <th scope="col">Built-in Tooling</th>
            <th scope="col">Version</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><a href="https://github.com/sebastienrousseau/langdev/" class="suite-link"><strong>langdev</strong></a></td>
            <td>Core Foundation</td>
            <td>TMUX IDE, MCP server, ai-pack, WebTTY, OSC 52</td>
            <td>v0.0.4</td>
          </tr>
          <tr>
            <td><a href="https://github.com/sebastienrousseau/tsdev/" class="suite-link"><strong>tsdev</strong></a></td>
            <td>TypeScript 5.8+</td>
            <td>pnpm, vtsls, Biome, Vitest, TMUX IDE</td>
            <td>v0.0.1</td>
          </tr>
          <tr>
            <td><a href="https://github.com/sebastienrousseau/jsdev/" class="suite-link"><strong>jsdev</strong></a></td>
            <td>Node.js 22 LTS</td>
            <td>Biome, ESLint, Prettier, Node test runner</td>
            <td>v0.0.1</td>
          </tr>
          <tr>
            <td><a href="https://github.com/sebastienrousseau/pythondev/" class="suite-link"><strong>pythondev</strong></a></td>
            <td>Python 3.12+</td>
            <td>uv, ruff, mypy, pytest, debugpy, Pyright</td>
            <td>v0.0.4</td>
          </tr>
          <tr>
            <td><a href="https://github.com/sebastienrousseau/rustdev/" class="suite-link"><strong>rustdev</strong></a></td>
            <td>Rust 1.85+</td>
            <td>rustup, rust-analyzer, clippy, cargo-audit, sccache</td>
            <td>v0.0.4</td>
          </tr>
          <tr>
            <td><a href="https://github.com/sebastienrousseau/godev/" class="suite-link"><strong>godev</strong></a></td>
            <td>Go 1.24+</td>
            <td>gopls, golangci-lint, delve, Go toolchain</td>
            <td>v0.0.4</td>
          </tr>
          <tr>
            <td><a href="https://github.com/sebastienrousseau/javadev/" class="suite-link"><strong>javadev</strong></a></td>
            <td>Java 21+</td>
            <td>OpenJDK 21, Maven, Gradle, JDTLS</td>
            <td>v0.0.4</td>
          </tr>
          <tr>
            <td><a href="https://github.com/sebastienrousseau/kotlindev/" class="suite-link"><strong>kotlindev</strong></a></td>
            <td>Kotlin 2.1+</td>
            <td>kotlinc, OpenJDK 21, Gradle, Maven, KLS</td>
            <td>v0.0.4</td>
          </tr>
          <tr>
            <td><a href="https://github.com/sebastienrousseau/swiftdev/" class="suite-link"><strong>swiftdev</strong></a></td>
            <td>Swift 6.0+</td>
            <td>Swift toolchain, SourceKit-LSP, swift-format</td>
            <td>v0.0.4</td>
          </tr>
          <tr>
            <td><a href="https://github.com/sebastienrousseau/llamadev/" class="suite-link"><strong>llamadev</strong></a></td>
            <td>Ollama &amp; Local LLMs</td>
            <td>Ollama, Python 3.12, LiteLLM, HF CLI</td>
            <td>v0.0.1</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section id="security" class="section">
  <div class="container text-center">
    <h2 class="section-title">Zero-Trust Hardened Security</h2>
    <p class="section-desc">Strict security guarantees verified in CI and container runtime.</p>
    <div class="grid-2x2">
      <div class="card">
        <h3>Unprivileged Non-Root</h3>
        <p>Runs as unprivileged dev user (UID/GID 1000). Drops all Linux capabilities (<code>cap_drop: [ALL]</code>) with <code>no-new-privileges:true</code>.</p>
      </div>
      <div class="card">
        <h3>Read-Only Root Filesystem</h3>
        <p>Immutable rootfs prevents container modification or persistent malware. Writable state is restricted to explicit tmpfs mounts.</p>
      </div>
      <div class="card">
        <h3>Supply Chain Integrity</h3>
        <p>Base images pinned to cryptographic SHA256 digests. Zero unpinned curl-to-sh scripts. Automated CycloneDX SBOM generation.</p>
      </div>
      <div class="card">
        <h3>Hermetic CI & SAST</h3>
        <p>Unit tests with Bats, ShellCheck linting, Hadolint OCI auditing, and Trivy CVE vulnerability scans.</p>
      </div>
    </div>
  </div>
</section>

<section id="faq" class="section">
  <div class="container narrow">
    <h2 class="section-title text-center">Frequently Asked Questions</h2>
    <div class="faq-stack">
      <div class="card">
        <h3>How quickly does a container start?</h3>
        <p>Quickly: dotfiles and plugins are baked into the image at build time, so a launch fetches nothing from the network.</p>
      </div>
      <div class="card">
        <h3>Can I customize the dotfiles?</h3>
        <p>Yes. Pass <code>DOTFILES_REPO</code> and <code>DOTFILES_REF</code> build arguments to inject your own chezmoi repository directly.</p>
      </div>
      <div class="card">
        <h3>How does WebTTY work on mobile/tablets?</h3>
        <p><code>make web</code> launches an authenticated ttyd session with OSC 52 clipboard synchronization accessible from Safari or Chrome.</p>
      </div>
    </div>
  </div>
</section>
