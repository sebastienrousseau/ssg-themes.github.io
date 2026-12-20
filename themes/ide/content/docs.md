---
layout: "page"
title: "Get started: install, models and shortcuts | Ondine"
description: "Install Ondine, open a project, make a first change with the agent, pick a model for each job and learn the shortcuts. Sample product documentation."
keywords: "ondine docs, ai code editor setup, keyboard shortcuts"
date: "2026-12-12"
translation_key: "docs"
breadcrumb_name: "Docs"
headline: "Get started with Ondine"
lead: "Install the editor, open a project and make your first change with the agent. It takes about ten minutes."
form_origin: "https://example.com"
author: "SSG Theme Suite"
name: "Ondine"
language: "en-GB"
app_version: "2.4.0"
app_category: "AI code editor"
app_summary: "Ondine is a fictional AI code editor for macOS, Windows and Linux that plans, edits and tests code with you. Sample content for the IDE theme."
price_currency: "GBP"
logo_alt: "Ondine logo"
lang_code: "EN"
lang_change: "Change language"
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
locale_path: "/ide/"
base_path: "/ide/"
en_current: " aria-current=\"true\""
fr_current: ""
locale_suffix: ""
slug_docs: "docs"
slug_changelog: "changelog"
label_home: "Ondine home"
label_menu: "Menu"
label_menu_toggle: "Toggle navigation menu"
label_nav: "Main navigation"
label_langs: "Language"
label_skip: "Skip to main content"
label_breadcrumb: "Breadcrumb"
nav_product: "Product"
nav_docs: "Docs"
nav_pricing: "Pricing"
nav_changelog: "Changelog"
cta_download: "Download"
cta_docs: "Read the docs"
label_col_product: "Product"
label_col_resources: "Resources"
label_col_legal: "Legal"
link_models: "Choosing a model"
link_shortcuts: "Keyboard shortcuts"
link_faq: "Questions and answers"
link_privacy: "Privacy"
link_security: "Data and security"
link_licence: "Theme licence (MIT)"
footer_desc: "An AI code editor for macOS, Windows and Linux that plans, edits and tests with you."
footer_note: "Ondine is a fictional product shown by the IDE theme. Its prices, versions, downloads and policies are sample content."
---

<h2 id="install">Install</h2>

<p>Download the build for your platform from the <a href="../#download">download section</a>, or install from a terminal:</p>

<pre><code>curl -fsSL https://example.com/ondine/install.sh | sh</code></pre>

<p>On Windows, run <code>irm https://example.com/ondine/install.ps1 | iex</code> in PowerShell. Ondine checks for updates at launch and installs them when you next restart it.</p>

<h2 id="open">Open a project</h2>

<p>Choose <strong>File › Open Folder</strong>, or run <code>ondine .</code> from a terminal inside the project. Ondine indexes the folder in the background; search and completions use the index as soon as it is ready.</p>

<h2 id="first-change">Make your first change</h2>

<ol>
<li>Press <kbd>⌘L</kbd> (<kbd>Ctrl+L</kbd> on Windows and Linux) to open the agent panel.</li>
<li>Describe the change in one sentence, as you would to a colleague.</li>
<li>Read the plan. Edit any step, then approve it with <kbd>⌘↵</kbd>.</li>
<li>Review each diff. Accept a hunk with <kbd>⌘↵</kbd> or reject it with <kbd>⌘⌫</kbd>.</li>
<li>Ask the agent to run your tests, or run them yourself in the terminal.</li>
</ol>

<h2 id="models">Choose a model</h2>

<p>Each job can use its own model. Local models run through Ollama or any OpenAI-compatible server; hosted models come with Pro or with your own API key. Set them in <strong>Settings › Models</strong>, or in the settings file:</p>

<pre><code># ~/.config/ondine/settings.toml
[models]
plan   = "local:coder-14b"
write  = "local:coder-7b"
review = "hosted:default"</code></pre>

<p>A local model needs 16 GB of memory. If a job has no model set, Ondine uses the one chosen for writing.</p>

<h2 id="shortcuts">Keyboard shortcuts</h2>

<table>
<thead><tr><th scope="col">Action</th><th scope="col">macOS</th><th scope="col">Windows and Linux</th></tr></thead>
<tbody>
<tr><td>Open the agent panel</td><td><kbd>⌘L</kbd></td><td><kbd>Ctrl+L</kbd></td></tr>
<tr><td>Accept a suggestion</td><td><kbd>Tab</kbd></td><td><kbd>Tab</kbd></td></tr>
<tr><td>Accept a hunk</td><td><kbd>⌘↵</kbd></td><td><kbd>Ctrl+Enter</kbd></td></tr>
<tr><td>Reject a hunk</td><td><kbd>⌘⌫</kbd></td><td><kbd>Ctrl+Backspace</kbd></td></tr>
<tr><td>Open the terminal</td><td><kbd>⌃`</kbd></td><td><kbd>Ctrl+`</kbd></td></tr>
<tr><td>Command palette</td><td><kbd>⇧⌘P</kbd></td><td><kbd>Ctrl+Shift+P</kbd></td></tr>
</tbody>
</table>

<h2 id="security">Data and security</h2>

<ul>
<li>Settings, history and the project index stay in <code>~/.config/ondine</code> and the project folder.</li>
<li>With a hosted model, only the files and lines needed for the current step are sent, directly to the provider.</li>
<li>Usage reports are off by default. Turn them on in <strong>Settings › Privacy</strong>.</li>
<li>Report a vulnerability to <a href="mailto:security@example.com">security@example.com</a>.</li>
</ul>
