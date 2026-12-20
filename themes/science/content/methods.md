---
name: "Science"
short_name: "Science"
title: "Methods and the maths behind them | Science"
description: "The algorithms Science uses, written out in MathML: Xoshiro256++, unbiased integers, floats, normal and exponential draws and quasi-random points."
keywords: "algorithms, xoshiro256++, box-muller, quasi-monte carlo, mathml"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "methods"
schema: "page"
changefreq: "monthly"
eyebrow: "Methods"
headline: "The methods behind each draw"
lead: "Every number Science returns comes from a published method. This page states each one, with the equation and its source."
nav_methods: "true"
brand_name: "Science"
brand_id: "your-library"
product_description: "A sample library for random sampling in scientific Rust: seeded generators, probability distributions and quasi-random sequences, plus an optional secure backend."
product_os: "Linux, macOS, Windows"
product_language: "Rust"
product_license: "[\"https://opensource.org/licenses/MIT\"]"
repo_url: "https://example.com/your-library/source/"
repo_label: "Source code"
package_url: "https://example.com/your-library/download/"
package_label: "Download"
api_docs_url: "https://example.com/your-library/api/"
api_docs_label: "API reference"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
licence_note: "Science is free software under the MIT licence."
form_origin: "https://example.com"
nav_science: "true"
version_label: "v1.1.0"
nav_feature_1_anchor: "a-fast-default-generator"
nav_feature_1_title: "A fast default"
nav_feature_1_desc: "Small state, seeded from the operating system."
nav_feature_2_anchor: "choosing-a-backend"
nav_feature_2_title: "Several backends"
nav_feature_2_desc: "Fast, small or cryptographically secure."
nav_feature_3_anchor: "reproducible-sequences"
nav_feature_3_title: "Reproducible sequences"
nav_feature_3_desc: "Seeds, snapshots and split streams."
nav_feature_4_anchor: "no-std-and-webassembly"
nav_feature_4_title: "no_std and WebAssembly"
nav_feature_4_desc: "Embedded and wasm32 builds checked in CI."
nav_start_desc: "Add the library and draw a first number."
nav_guide_desc: "Methods, backends and build features."
nav_migration_desc: "Move over from another random-number library."
nav_performance_desc: "How to time each backend on your hardware."
footer_feature_1_anchor: "a-fast-default-generator"
footer_feature_1_label: "Default generator"
footer_feature_2_anchor: "choosing-a-backend"
footer_feature_2_label: "Backends"
footer_feature_3_anchor: "distributions"
footer_feature_3_label: "Distributions"
footer_feature_4_anchor: "reproducible-sequences"
footer_feature_4_label: "Reproducible sequences"
footer_feature_5_anchor: "quasi-random-sequences"
footer_feature_5_label: "Quasi-random sequences"
footer_feature_6_anchor: "no-std-and-webassembly"
footer_feature_6_label: "no_std and WebAssembly"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

<h2 id="the-default-generator">The default generator</h2>

`Random::new()` uses Xoshiro256++, which keeps four 64-bit words of state,
s₀ to s₃, and returns their scrambled sum before each update:

<div class="sci-equation"><math display="block"><mtext>out</mtext><mo>=</mo><mtext>rotl</mtext><mo>(</mo><msub><mi>s</mi><mn>0</mn></msub><mo>+</mo><msub><mi>s</mi><mn>3</mn></msub><mo>,</mo><mn>23</mn><mo>)</mo><mo>+</mo><msub><mi>s</mi><mn>0</mn></msub></math><span class="sci-eqno">(1)</span></div>

Its period is 2²⁵⁶ − 1. It passes the standard statistical test batteries,
and it is not cryptographically secure: enough output reveals the state.

<h2 id="unbiased-integers">Unbiased integers</h2>

Taking a 64-bit draw *x* modulo *n* favours small values whenever *n* does
not divide 2⁶⁴. Science rejects any draw at or above the largest multiple of
*n*, so every value in [0, *n*) is equally likely:

<div class="sci-equation"><math display="block"><mi>x</mi><mo>&lt;</mo><msup><mn>2</mn><mn>64</mn></msup><mo>−</mo><mo>(</mo><msup><mn>2</mn><mn>64</mn></msup><mo lspace="0.3em" rspace="0.3em">mod</mo><mi>n</mi><mo>)</mo></math><span class="sci-eqno">(2)</span></div>

<h2 id="floating-point-numbers">Floating-point numbers</h2>

A double has 53 bits of precision. Science keeps the top 53 bits of a draw
and scales them, so the result lies in [0, 1) on an even grid of step 2⁻⁵³:

<div class="sci-equation"><math display="block"><mi>u</mi><mo>=</mo><mo>⌊</mo><mi>x</mi><mo>/</mo><msup><mn>2</mn><mn>11</mn></msup><mo>⌋</mo><mo>·</mo><msup><mn>2</mn><mrow><mo>−</mo><mn>53</mn></mrow></msup></math><span class="sci-eqno">(3)</span></div>

<h2 id="distributions">Distributions</h2>

Normal draws use the Box–Muller transform of two uniform draws *u*₁ and *u*₂:

<div class="sci-equation"><math display="block"><mi>z</mi><mo>=</mo><msqrt><mo>−</mo><mn>2</mn><mi>ln</mi><msub><mi>u</mi><mn>1</mn></msub></msqrt><mi>cos</mi><mo>(</mo><mn>2</mn><mi>π</mi><msub><mi>u</mi><mn>2</mn></msub><mo>)</mo></math><span class="sci-eqno">(4)</span></div>

Exponential draws with rate λ invert the distribution function:

<div class="sci-equation"><math display="block"><mi>x</mi><mo>=</mo><mo>−</mo><mfrac><mrow><mi>ln</mi><mo>(</mo><mn>1</mn><mo>−</mo><mi>u</mi><mo>)</mo></mrow><mi>λ</mi></mfrac></math><span class="sci-eqno">(5)</span></div>

<h2 id="quasi-random-sequences">Quasi-random sequences</h2>

The Van der Corput sequence in base *b* mirrors the digits *d*ₖ of *n* about
the radix point. Halton points use a different prime base per dimension;
Sobol points use direction numbers instead.

<div class="sci-equation"><math display="block"><msub><mi>φ</mi><mi>b</mi></msub><mo>(</mo><mi>n</mi><mo>)</mo><mo>=</mo><munderover><mo>∑</mo><mrow><mi>k</mi><mo>=</mo><mn>0</mn></mrow><mi>K</mi></munderover><msub><mi>d</mi><mi>k</mi></msub><msup><mi>b</mi><mrow><mo>−</mo><mi>k</mi><mo>−</mo><mn>1</mn></mrow></msup></math><span class="sci-eqno">(6)</span></div>

<h2 id="monte-carlo-error">Monte Carlo error</h2>

With *N* random points, the error of a Monte Carlo estimate shrinks as

<div class="sci-equation"><math display="block"><mi>ε</mi><mo>=</mo><mi>O</mi><mo>(</mo><msup><mi>N</mi><mrow><mo>−</mo><mn>1</mn><mo>/</mo><mn>2</mn></mrow></msup><mo>)</mo></math><span class="sci-eqno">(7)</span></div>

whatever the dimension. For an integrand of bounded variation, the
Koksma–Hlawka inequality bounds the error of *N* low-discrepancy points in
*d* dimensions by

<div class="sci-equation"><math display="block"><mi>ε</mi><mo>=</mo><mi>O</mi><mo>(</mo><msup><mrow><mo>(</mo><mi>log</mi><mi>N</mi><mo>)</mo></mrow><mi>d</mi></msup><mo>/</mo><mi>N</mi><mo>)</mo></math><span class="sci-eqno">(8)</span></div>

which is smaller for moderate *d* and large *N*. The
[examples page](/examples/#estimate-pi) compares the two on one integral.

## Sources

1. Blackman, D. and Vigna, S. (2021). Scrambled linear pseudorandom number
   generators. *ACM Transactions on Mathematical Software*, 47(4).
2. Box, G. E. P. and Muller, M. E. (1958). A note on the generation of
   random normal deviates. *Annals of Mathematical Statistics*, 29(2).
3. Halton, J. H. (1960). On the efficiency of certain quasi-random
   sequences of points in evaluating multi-dimensional integrals.
   *Numerische Mathematik*, 2.
4. Niederreiter, H. (1992). *Random Number Generation and Quasi-Monte Carlo
   Methods*. SIAM.
