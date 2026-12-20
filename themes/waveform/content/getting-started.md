---
title: "Get started with Waveform: your first wave"
description: "Install the library, size a canvas and draw your first animated wave, with the options each wave takes."
author: "Waveform"
date: "2026-01-12"
layout: "doc"
language: "en-GB"
schema: "page"
translation_key: "getting-started"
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
<h1>Get started with Waveform</h1>
<p class="lead">Install the package, point it at a canvas and describe a wave. The whole setup fits on one screen.</p>
<h2 id="install">Install</h2>
<p>The library has no runtime dependencies. Add it with your package manager:</p>
<pre class="code-block"><code>npm install your-library</code></pre>
<h2 id="first-wave">Your first wave</h2>
<p>Give the canvas a size in CSS, then create the generator and start it:</p>
<pre class="code-block"><code><span class="kw">import</span> { create } <span class="kw">from</span> <span class="str">"your-library"</span>;&#10;<span class="kw">const</span> waves = <span class="fn">create</span>(document.<span class="fn">querySelector</span>(<span class="str">"canvas"</span>), {
  waves: [{ amplitude: <span class="num">28</span>, wavelength: <span class="num">160</span>, speed: <span class="num">0.03</span> }],
});
waves.<span class="fn">start</span>(); <span class="cmt">// draws until you call pause()</span></code></pre>
<p>Each wave takes the options in the table below. Anything you leave out keeps its default.</p>
<table>
<thead><tr><th scope="col">Option</th><th scope="col">Default</th><th scope="col">What it sets</th></tr></thead>
<tbody>
<tr><td><code>amplitude</code></td><td>28</td><td>Height of the wave in pixels</td></tr>
<tr><td><code>wavelength</code></td><td>160</td><td>Distance between two crests</td></tr>
<tr><td><code>speed</code></td><td>0.03</td><td>Phase step per frame</td></tr>
</tbody>
</table>
<h2 id="motion">Reduced motion</h2>
<p>When the visitor asks the system for reduced motion, the generator draws one still frame and waits. A play button starts it on request.</p>
<p>Every animation that runs longer than five seconds needs a way to pause it. Give each canvas a button that calls <code>pause()</code> and <code>play()</code>.</p>
<h2 id="next">Next steps</h2>
<ul>
<li><a href="/examples/">Browse the live examples</a></li>
<li><a href="/api/">Read the API reference</a></li>
</ul>
