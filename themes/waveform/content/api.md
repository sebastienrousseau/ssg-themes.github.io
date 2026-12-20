---
title: "Waveform API reference: every function and option"
description: "Every function and option the library exports, with defaults, examples and answers to common questions."
author: "Waveform"
date: "2026-01-12"
layout: "doc"
language: "en-GB"
schema: "page"
translation_key: "api"
name: "Waveform"
short_name: "Library"
keywords: "animation library, canvas, sine waves, live demos"
news_publication_date: "2026-01-12"
brand_name: "Waveform"
og_type: "website"
theme_color_light: "#f8fafc"
theme_color_dark: "#020617"
copyright_year: "2026"
copyright_holder: "Waveform contributors"
licence_note: "Sample content, MIT licence."
repo_label: "Source"
repo_url: "https://example.com/your-library"
cta_label: "Get started"
cta_url: "/getting-started/"
home_label: "Back to the home page"
nav_1_label: "Home"
nav_1_url: "/"
nav_2_label: "Get started"
nav_2_url: "/getting-started/"
nav_3_label: "Examples"
nav_3_url: "/examples/"
nav_4_label: "API"
nav_4_url: "/api/"
foot_1_label: "Get started"
foot_1_url: "/getting-started/"
foot_2_label: "Examples"
foot_2_url: "/examples/"
foot_3_label: "API"
foot_3_url: "/api/"
foot_4_label: "Source"
foot_4_url: "https://example.com/your-library"
---
<h1>Waveform API reference</h1>
<p class="lead">Every function and option the library exports, with its default value.</p>
<h2 id="create">create(canvas, options)</h2>
<p>Returns a generator bound to the canvas. It sizes the backing store to the canvas box and the screen's pixel ratio.</p>
<pre class="code-block"><code><span class="kw">const</span> waves = <span class="fn">create</span>(canvas, { waves: [], pixelRatio: <span class="num">2</span> });</code></pre>
<h2 id="add-wave">addWave(wave)</h2>
<p>Adds one layer on top of the others and returns its index.</p>
<pre class="code-block"><code>waves.<span class="fn">addWave</span>({ amplitude: <span class="num">20</span>, wavelength: <span class="num">120</span> });</code></pre>
<h2 id="pause">pause() and play()</h2>
<p>Stop and resume the drawing loop. The last frame stays on the canvas while it is paused.</p>
<h2 id="options">Options</h2>
<table>
<thead><tr><th scope="col">Option</th><th scope="col">Default</th></tr></thead>
<tbody>
<tr><td><code>waves</code></td><td>One default wave</td></tr>
<tr><td><code>pixelRatio</code></td><td>The screen's, up to 2</td></tr>
<tr><td><code>reducedMotion</code></td><td>Follow the system setting</td></tr>
</tbody>
</table>
<h2 id="questions">Questions</h2>
<details class="card faq-item">
<summary>Does it work without a build step?</summary>
<p>Yes. Load the module from your own server and call <code>create</code>.</p>
</details>
<details class="card faq-item">
<summary>How do I stop every wave at once?</summary>
<p>Call <code>pause()</code> on the generator. Each layer stops on its current frame.</p>
</details>
