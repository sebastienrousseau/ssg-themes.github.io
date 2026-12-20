---
name: "Science"
short_name: "Science"
title: "Worked examples for random sampling | Science"
description: "Three short Rust programs that use Science: estimating π with Halton points, a seeded random walk and a Poisson process, each with what to expect."
keywords: "monte carlo example, random walk, poisson process, rust examples"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "examples"
schema: "page"
changefreq: "monthly"
eyebrow: "Examples"
headline: "Examples you can run and rerun"
lead: "Each example is one file in the repository's examples folder. Run it with cargo run --example and a fixed seed gives the same output every time."
nav_examples: "true"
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

<h2 id="estimate-pi">Estimate π with Halton points</h2>

Count how many points of the unit square fall inside the quarter circle, then
multiply the fraction by four. The same budget of points goes to a Halton
sequence and to seeded random draws.

```rust
use your_library::{Random, quasi::Halton};

fn main() {
    let n = 65_536;
    let inside = |(x, y): (f64, f64)| x * x + y * y <= 1.0;

    let mut halton = Halton::new(&[2, 3]);
    let q = (0..n).filter(|_| inside(halton.next_pair())).count();

    let mut rng = Random::from_u64_seed(42);
    let r = (0..n).filter(|_| inside((rng.double(), rng.double()))).count();

    println!("Halton: {}", 4.0 * q as f64 / n as f64);
    println!("Random: {}", 4.0 * r as f64 / n as f64);
}
```

With 65,536 points the Halton estimate is 3.14166, an error of 7 × 10⁻⁵.
Across 20 seeds, the random estimate missed by 0.004 on average. These
figures were computed for this page with a short Python script; the Halton
value is the same in any correct implementation, because the sequence has
no seed.

<h2 id="random-walk">Simulate a random walk</h2>

Add up normal steps from a seeded generator. Plot the two columns and you
get the same path on every run and every platform.

```rust
use your_library::{Random, dist::Normal};

fn main() {
    let mut rng = Random::from_u64_seed(7);
    let step = Normal::new(0.0, 1.0);
    let mut x = 0.0;
    for t in 1..=80 {
        x += step.sample(&mut rng);
        println!("{t}\t{x:.3}");
    }
}
```

<h2 id="poisson-process">Model a Poisson process</h2>

The gaps between events of a Poisson process with rate λ are exponential
with mean 1/λ. Draw them by inversion, as in equation (5) on the
[methods page](/methods/#distributions), add them up, and compare a
histogram of the gaps with the exponential density.

```rust
use your_library::{Random, dist::Exponential};

fn main() {
    let mut rng = Random::from_u64_seed(11);
    let gap = Exponential::new(1.0); // one event per unit of time
    let mut t = 0.0;
    let times: Vec<f64> = (0..2_000)
        .map(|_| { t += gap.sample(&mut rng); t })
        .collect();
    println!("last event at t = {:.1}", times[times.len() - 1]);
}
```

## Where are the files?

In the `examples` folder of the [source code](https://example.com/your-library/source/).
Each file starts with a comment giving the command that runs it.
