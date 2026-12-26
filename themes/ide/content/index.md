---
layout: "index"
title: "IDE: a theme for AI code editor websites"
description: "A sample AI code editor site: plan, write, review, test and ship from one window, with local models, pricing, downloads and release notes."
keywords: "ide website theme, ai code editor, developer app landing page"
date: "2026-12-12"
news_publication_date: "2026-12-12"
translation_key: "home"
pill_tag: "New"
pill_text: "IDE 2.4: agents in parallel worktrees"
headline: "The editor that shows its work."
lead: "IDE is an AI code editor that plans a change, edits your files and runs your tests, then waits for you to approve every line."
cta_download_mac: "Download for Mac"
hero_note: "Also for Windows and Linux. Free for personal use."
ed_explorer: "Explorer"
ed_accept: "Accept"
ed_reject: "Reject"
ed_accept_key: "⌘ Return"
ed_reject_key: "⌘ Delete"
ed_agent: "Agent"
ed_model: "Local model"
ed_prompt: "Charge tax per line, not per order, and keep the tests green."
ed_step_1: "Read checkout.ts and tax.ts"
ed_step_2: "Moved rounding into lineTotal()"
ed_step_3: "Ran npm test: 14 passed"
ed_reply: "Two files changed. Order totals now match the invoice to the penny. Review the diff?"
ed_input: "Ask IDE to change something…"
ed_tests: "✓ 14 tests passed"
ed_caption: "The IDE editor: a file tree, checkout.ts with an inline diff that moves tax rounding into a lineTotal function, and an agent panel listing the steps it took and a passing test run."
form_origin: "https://example.com"
author: "SSG Theme Suite"
name: "IDE"
language: "en-GB"
app_version: "2.4.0"
app_category: "AI code editor"
app_summary: "IDE is a fictional AI code editor for macOS, Windows and Linux that plans, edits and tests code with you. Sample content for the IDE theme."
price_currency: "GBP"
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
label_home: "IDE home"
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
footer_note: "IDE is a fictional product shown by the IDE theme. Its prices, versions, downloads and policies are sample content."
---

<section id="product" class="band">
  <div class="wrap">
    <div class="band-head">
      <h2>From first idea to pull request.</h2>
      <p>Five jobs, one window, in the order you already work.</p>
    </div>
    <div class="bento">
      <div class="tile">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/></svg></span>
        <span class="job">Plan</span>
        <h3>Agree the plan before a line changes.</h3>
        <p>Describe the change in a sentence. IDE reads the code it needs and replies with numbered steps you can edit.</p>
<pre class="well"><code>1  Read src/checkout.ts and src/tax.ts
2  Move rounding into lineTotal()
3  Update tests/checkout.test.ts
<span class="d">Approve plan  ⌘↵</span></code></pre>
      </div>
      <div class="tile">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 4l-4 16"/></svg></span>
        <span class="job">Write</span>
        <h3>Suggestions that know the whole project.</h3>
        <p>Completions draw on your types, tests and recent edits, not only the open file. Tab accepts; Esc dismisses.</p>
<pre class="well"><code><span class="k">export function</span> <span class="f">lineTotal</span>(l: <span class="t">Line</span>) {
  <span class="k">return</span> <span class="d">round(l.price * l.qty * (1 + TAX_RATE));</span>
}</code></pre>
      </div>
      <div class="tile tile-sm">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M6 3v12M18 9v12M6 15a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM18 3a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM6 6h6a3 3 0 0 1 3 3"/></svg></span>
        <span class="job">Review</span>
        <h3>Every edit is a diff you approve.</h3>
        <p>Changes arrive as hunks you accept or reject. Nothing is saved until you say so.</p>
<pre class="well"><code>src/checkout.ts  <span class="add">+6</span> <span class="del">−2</span>
src/tax.ts       <span class="add">+1</span> <span class="del">−1</span></code></pre>
      </div>
      <div class="tile tile-sm">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/></svg></span>
        <span class="job">Test</span>
        <h3>Tests run before you see the result.</h3>
        <p>The agent runs your test command and fixes what fails, within the limit you set.</p>
<pre class="well"><code>$ npm test
<span class="ok">✓ 14 passed</span> <span class="d">(1.9 s)</span></code></pre>
      </div>
      <div class="tile tile-sm">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M21 3 10 14M21 3l-7 18-4-7-7-4z"/></svg></span>
        <span class="job">Ship</span>
        <h3>Commit and open the pull request.</h3>
        <p>IDE drafts the commit message from the diff and opens the pull request with the test run attached.</p>
<pre class="well"><code>$ git commit -m "Round tax per line"
<span class="ok">→ Pull request opened</span></code></pre>
      </div>
    </div>
  </div>
</section>

<section id="privacy" class="band">
  <div class="wrap">
    <div class="band-head">
      <h2>Your code stays on your machine.</h2>
      <p>Choose the model for each job. Local models never leave your computer; hosted ones see only what you send.</p>
    </div>
    <div class="bento bento-3">
      <div class="tile">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="11" rx="2"/><path d="M2 19h20"/></svg></span>
        <h3>Local models, offline.</h3>
        <p>Run open-weight models through Ollama or any OpenAI-compatible server on your own hardware, with the network switched off.</p>
      </div>
      <div class="tile">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3"/></svg></span>
        <h3>Your keys, your bill.</h3>
        <p>Bring an API key from the provider you already pay. Requests go from your machine to theirs, not through IDE.</p>
      </div>
      <div class="tile">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/></svg></span>
        <h3>Nothing kept, nothing trained.</h3>
        <p>IDE stores no code on its servers and trains no model on it. Usage reports stay off until you turn them on.</p>
      </div>
    </div>
  </div>
</section>

<section id="integrations" class="band">
  <div class="wrap">
    <div class="band-head">
      <h2>Works with what you already use.</h2>
      <p>Open standards first, so your setup comes with you.</p>
    </div>
    <ul class="chips">
      <li><strong>Git</strong>Branches, worktrees, blame and staging, built in.</li>
      <li><strong>Language servers</strong>Any LSP server for definitions, renames and diagnostics.</li>
      <li><strong>Model Context Protocol</strong>Give the agent your own tools: databases, tickets, docs.</li>
      <li><strong>Dev Containers</strong>Open a devcontainer.json project and work inside it.</li>
      <li><strong>Remote over SSH</strong>Edit and run code on a server as if it were local.</li>
      <li><strong>Your keymap</strong>Vim, Emacs or VS Code bindings, with a settings import.</li>
    </ul>
  </div>
</section>

<section id="pricing" class="band">
  <div class="wrap">
    <div class="band-head">
      <h2>Free to start. Pro when you need more.</h2>
      <p>Every plan includes the editor, local models and Git. You pay for hosted models and team controls.</p>
    </div>
    <div class="bento bento-3">
      <div class="tile plan">
        <h3>Free</h3>
        <p class="price">£0 <small>per month</small></p>
        <p>For personal projects.</p>
        <ul><li>Unlimited use with local models</li><li>Plan, write, review and test</li><li>Community forum</li></ul>
        <a class="btn btn-secondary" href="#download">Download free</a>
      </div>
      <div class="tile plan is-featured">
        <h3>Pro</h3>
        <p class="price">£16 <small>per month</small></p>
        <p>For professional developers.</p>
        <ul><li>Hosted models, 500 agent runs a month</li><li>Parallel agents in worktrees</li><li>Email support</li></ul>
        <a class="btn btn-primary" href="#download">Start a 14-day trial</a>
      </div>
      <div class="tile plan">
        <h3>Team</h3>
        <p class="price">£32 <small>per user, per month</small></p>
        <p>For teams that share a codebase.</p>
        <ul><li>Shared rules and prompts</li><li>Single sign-on and audit log</li><li>One invoice for the team</li></ul>
        <a class="btn btn-secondary" href="mailto:sales@example.com">Contact sales</a>
      </div>
    </div>
    <p class="fine">Sample prices for a fictional product.</p>
  </div>
</section>

<section id="download" class="band">
  <div class="wrap">
    <div class="band-head">
      <h2>Download IDE 2.4.</h2>
      <p>Signed builds for every desktop. No account needed.</p>
    </div>
    <div class="bento bento-3">
      <div class="tile platform">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/></svg></span>
        <h3>macOS</h3>
        <dl><dt>Chip</dt><dd>Apple silicon or Intel</dd><dt>Requires</dt><dd>macOS 13 Ventura or later</dd><dt>Package</dt><dd>.dmg, universal</dd></dl>
        <a class="btn btn-primary" href="https://example.com/ide/download/macos">Download for Mac</a>
      </div>
      <div class="tile platform">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 5l8-1v8H3zM13 3.8 21 3v9h-8zM3 13h8v7l-8-1zM13 13h8v8l-8-1z"/></svg></span>
        <h3>Windows</h3>
        <dl><dt>Chip</dt><dd>x64 or Arm64</dd><dt>Requires</dt><dd>Windows 10 (22H2) or 11</dd><dt>Package</dt><dd>.exe installer</dd></dl>
        <a class="btn btn-primary" href="https://example.com/ide/download/windows">Download for Windows</a>
      </div>
      <div class="tile platform">
        <span class="tile-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 17l6-6-6-6M12 19h8"/></svg></span>
        <h3>Linux</h3>
        <dl><dt>Chip</dt><dd>x86-64 or Arm64</dd><dt>Requires</dt><dd>glibc 2.31 or later</dd><dt>Package</dt><dd>.deb, .rpm, AppImage</dd></dl>
        <a class="btn btn-primary" href="https://example.com/ide/download/linux">Download for Linux</a>
      </div>
    </div>
    <div class="cmds" data-copy-label="Copy" data-copied-label="Copied">
      <h3>Or install from a terminal</h3>
      <div class="cmd" data-cmd="macOS and Linux">
        <p>macOS and Linux</p>
<pre class="well"><code>curl -fsSL https://example.com/ide/install.sh | sh</code></pre>
      </div>
      <div class="cmd" data-cmd="Windows PowerShell">
        <p>Windows PowerShell</p>
<pre class="well"><code>irm https://example.com/ide/install.ps1 | iex</code></pre>
      </div>
      <p class="fine">Every platform needs 8 GB of memory, or 16 GB to run local models.</p>
    </div>
  </div>
</section>

<section id="release" class="band">
  <div class="wrap">
    <div class="release">
      <div>
        <p class="eyebrow">Latest release</p>
        <p class="release-version">IDE 2.4</p>
        <p><time datetime="2026-12-12">12 December 2026</time></p>
      </div>
      <div>
        <h2>What’s new in 2.4</h2>
        <ul><li>Run up to four agents at once, each in its own Git worktree.</li><li>Plans show which files each step will touch before you approve them.</li><li>Test output streams into the agent panel as it runs.</li></ul>
        <a class="inline-link" href="changelog/">Read the 2.4 release notes</a>
      </div>
    </div>
  </div>
</section>

<section class="faq band" id="faq" aria-labelledby="faq-heading">
  <div class="wrap">
    <div class="band-head">
      <h2 id="faq-heading" class="faq-title">Questions? Answers.</h2>
    </div>
    <div class="faq-list">
    <details class="faq-item"><summary>Is IDE free?</summary><div class="faq-answer"><p>The editor, local models and Git features are free for personal use, with no time limit. Pro adds hosted models and parallel agents; Team adds shared rules, single sign-on and an audit log.</p></div></details>
    <details class="faq-item"><summary>Is there a trial of Pro?</summary><div class="faq-answer"><p>Yes. Pro is free for 14 days with no card. When the trial ends, IDE moves back to the Free plan unless you subscribe.</p></div></details>
    <details class="faq-item"><summary>Does my code leave my machine?</summary><div class="faq-answer"><p>Not with a local model. With a hosted model, IDE sends only the files and lines the agent needs for the current step, straight to the provider you chose.</p></div></details>
    <details class="faq-item"><summary>Which models can I use?</summary><div class="faq-answer"><p>Any model served through Ollama or an OpenAI-compatible endpoint, plus the hosted models included with Pro. You can set a different model for planning, writing and review.</p></div></details>
    <details class="faq-item"><summary>Can I bring my VS Code settings?</summary><div class="faq-answer"><p>Yes. On first launch IDE offers to import your keybindings, colour theme and settings from VS Code. Extensions are not imported.</p></div></details>
    <details class="faq-item"><summary>What do I need to run it?</summary><div class="faq-answer"><p>macOS 13 or later, Windows 10 (22H2) or later, or Linux with glibc 2.31 or later, and 8 GB of memory. Local models need 16 GB.</p></div></details>
    </div>
  </div>
</section>

<section class="band closing">
  <div class="wrap-read">
    <h2>Your next change starts here.</h2>
    <p>Download IDE and hand it the first task on your list.</p>
    <div class="cta-row">
      <a class="btn btn-primary btn-lg" href="#download">Download for Mac</a>
      <a class="btn btn-secondary btn-lg" href="docs/">Read the docs</a>
    </div>
  </div>
</section>
