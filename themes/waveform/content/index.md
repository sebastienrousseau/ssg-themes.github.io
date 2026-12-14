---
title: "Waveform | Interactive wave visualisation documentation template for SSG"
description: "Show how individual waves combine, using an interactive playground and practical explanations for developers and learners."
author: "Your library"
date: "2026-01-12"
layout: "index"
language: "en-GB"
schema: "page"
translation_key: "index"
name: "Your library"
short_name: "Library"
keywords: "animation library, canvas, sine waves, live demos"
news_publication_date: "2026-01-12"
brand_name: "Your library"
og_type: "website"
theme_color_light: "#f8fafc"
theme_color_dark: "#020617"
copyright_year: "2026"
copyright_holder: "Your library contributors"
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
wave_regions: "true"
---
<section class="editorial-hero">
<p class="eyebrow">Canvas animation library</p>
<h1>Bring motion into focus.</h1>
<p>Create layered canvas waves with a small API. Adjust the motion, preview the result and keep reduced-motion preferences in mind.</p>
<p class="cta-row"><a class="button" href="/getting-started/">Get started</a> <a class="btn-secondary" href="/examples/">See the examples</a></p>
</section>
<section class="editorial-section">
<div class="editorial-grid">
<div>
<p class="eyebrow">Foundations</p>
<h2>Start with one wave</h2>
<p>A small API: pick a canvas, describe a wave, call start. The defaults look good before you tune anything.</p>
<p class="editorial-actions"><a class="btn-secondary" href="/getting-started/">Read the guide</a></p>
</div>
<div class="editorial-media">
<figure class="wave-stage" data-wave data-amplitude="34" data-wavelength="180" data-speed="0.03" data-layers="1">
<canvas role="img" aria-label="One sine wave moving from left to right"></canvas>
<figcaption>One wave, default settings.</figcaption>
</figure>
</div>
</div>
</section>
<section class="editorial-section alt">
<div class="editorial-grid">
<div>
<p class="eyebrow">Layers</p>
<h2>Stack waves for depth</h2>
<p>Each layer has its own amplitude, wavelength and speed. Offset them a little and the motion reads as depth.</p>
<p class="editorial-actions"><a class="btn-secondary" href="/examples/">Browse the examples</a></p>
</div>
<div class="editorial-media">
<figure class="wave-stage" data-wave data-amplitude="40" data-wavelength="140" data-speed="0.025" data-layers="3">
<canvas role="img" aria-label="Three layered sine waves in different colours"></canvas>
<figcaption>Three layers, each at its own speed.</figcaption>
</figure>
</div>
</div>
</section>
<section class="editorial-section">
<div class="dual-callouts">
<div class="callout-card">
<p class="eyebrow">Guides</p>
<h2>Recipes for real pages</h2>
<p>Short, focused examples you can copy into a project.</p>
<ul class="link-list">
<li><a href="/examples/#backgrounds">Section backgrounds</a></li>
<li><a href="/examples/#accents">Interface accents</a></li>
<li><a href="/getting-started/#motion">Reduced motion</a></li>
</ul>
</div>
<div class="callout-card">
<p class="eyebrow">Reference</p>
<h2>The whole API on one page</h2>
<p>Every option and method, with its default.</p>
<ul class="link-list">
<li><a href="/api/#create">create()</a></li>
<li><a href="/api/#add-wave">addWave()</a></li>
<li><a href="/api/#pause">pause() and play()</a></li>
</ul>
</div>
</div>
</section>
