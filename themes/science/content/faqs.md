---
name: "Science"
short_name: "Science"
title: "Questions about random numbers in Rust | Science"
description: "Short answers about Science: whether it is secure, getting the same numbers on every run, no_std builds, picking a backend and the licence."
keywords: "faq, random numbers, reproducible, no_std"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "faqs"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Questions about Science"
lead: "Short answers on security, repeatable runs, no_std builds, choosing a backend and the licence. Other pages give the detail."
nav_faqs: "true"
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

<section class="faq" aria-labelledby="faq-heading">
<h2 id="faq-heading" class="faq-title">Using Science</h2>
<div class="faq-list">
<details class="faq-item"><summary>What is Science?</summary><div class="faq-answer"><p>A free, open-source random-number library for Rust with a fast default generator, optional backends, distributions and quasi-random sequences.</p></div></details>
<details class="faq-item"><summary>Is it cryptographically secure?</summary><div class="faq-answer"><p>The default generator is not. Turn on the crypto feature and use Random::new_secure() for secrets.</p></div></details>
<details class="faq-item"><summary>Can I get the same numbers on every run?</summary><div class="faq-answer"><p>Yes. Seed the generator yourself with from_u64_seed and the sequence is the same on every run and platform.</p></div></details>
<details class="faq-item"><summary>Does it work without the standard library?</summary><div class="faq-answer"><p>Yes. With default features off, the core builds for embedded targets and wasm32 without an allocator.</p></div></details>
<details class="faq-item"><summary>Which backend should I use?</summary><div class="faq-answer"><p>The default for simulations, games and tests; PCG when memory is tight; ChaCha20 for anything secret.</p></div></details>
<details class="faq-item"><summary>What does it cost, and under which licence?</summary><div class="faq-answer"><p>Nothing. Science is free software under the MIT licence.</p></div></details>
</div>
</section>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is Science?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A free, open-source random-number library for Rust with a fast default generator, optional backends, distributions and quasi-random sequences."
      }
    },
    {
      "@type": "Question",
      "name": "Is it cryptographically secure?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The default generator is not. Turn on the crypto feature and use Random::new_secure() for secrets."
      }
    },
    {
      "@type": "Question",
      "name": "Can I get the same numbers on every run?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. Seed the generator yourself with from_u64_seed and the sequence is the same on every run and platform."
      }
    },
    {
      "@type": "Question",
      "name": "Does it work without the standard library?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. With default features off, the core builds for embedded targets and wasm32 without an allocator."
      }
    },
    {
      "@type": "Question",
      "name": "Which backend should I use?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The default for simulations, games and tests; PCG when memory is tight; ChaCha20 for anything secret."
      }
    },
    {
      "@type": "Question",
      "name": "What does it cost, and under which licence?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Nothing. Science is free software under the MIT licence."
      }
    }
  ]
}
</script>
