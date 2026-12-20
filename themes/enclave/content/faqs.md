---
name: "Enclave"
short_name: "Enclave"
title: "Questions about post-quantum key exchange | Enclave"
description: "Short answers about Enclave: choosing an ML-KEM parameter set, FIPS 140-3 status, no_std builds, use from JavaScript and the licence."
keywords: "faq, ML-KEM, no_std, WebAssembly"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "faqs"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Questions about Enclave"
lead: "Short answers first; the other pages have the detail."
nav_faqs: "true"
brand_name: "Enclave"
brand_id: "your-library"
product_description: "A sample post-quantum cryptography library implementing ML-KEM (FIPS 203) key encapsulation."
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
licence_note: "Enclave is free software under the MIT licence."
form_origin: "https://example.com"
nav_feature_1_anchor: "ml-kem-key-encapsulation"
nav_feature_1_title: "ML-KEM"
nav_feature_1_desc: "Three parameter sets behind one trait."
nav_feature_2_anchor: "known-answer-tests"
nav_feature_2_title: "Known-answer tests"
nav_feature_2_desc: "Checked against the published test vectors."
nav_feature_3_anchor: "constant-time-arithmetic"
nav_feature_3_title: "Timing side channels"
nav_feature_3_desc: "No branches or division on secret values."
nav_feature_4_anchor: "webassembly-and-no-std"
nav_feature_4_title: "WebAssembly"
nav_feature_4_desc: "Bindings for browsers and JavaScript runtimes."
nav_start_desc: "Add the library and run a first key exchange."
nav_guide_desc: "Types, parameter sets and build features."
nav_migration_desc: "Upgrade between versions of the library."
nav_performance_desc: "How to measure timings on your hardware."
footer_feature_1_anchor: "ml-kem-key-encapsulation"
footer_feature_1_label: "ML-KEM"
footer_feature_2_anchor: "known-answer-tests"
footer_feature_2_label: "Known-answer tests"
footer_feature_3_anchor: "constant-time-arithmetic"
footer_feature_3_label: "Timing side channels"
footer_feature_4_anchor: "no-unsafe-code"
footer_feature_4_label: "No unsafe code"
footer_feature_5_anchor: "secrets-wiped-on-drop"
footer_feature_5_label: "Secrets wiped on drop"
footer_feature_6_anchor: "webassembly-and-no-std"
footer_feature_6_label: "WebAssembly"
---
## What is Enclave?

A free, open-source Rust library implementing ML-KEM, the post-quantum key-encapsulation mechanism standardised in FIPS 203, with the ML-KEM-512, ML-KEM-768 and ML-KEM-1024 parameter sets.

## Which parameter set should I use?

ML-KEM-768, security category 3, is the default. ML-KEM-512 has smaller keys at category 1, and ML-KEM-1024 reaches category 5. All three share one API.

## Is it FIPS 140-3 validated?

No. Passing the FIPS 203 test vectors is not a FIPS 140-3 validation, which applies to a whole cryptographic module.

## Does it work without the standard library?

Yes. With default features turned off, the core builds for no_std targets that provide alloc. You pass in your own random-number generator.

## Can I use it from JavaScript?

Yes, through the WebAssembly bindings crate, which wraps ML-KEM-768.

## What does it cost, and under which licence?

Nothing. Enclave is free software under the MIT licence.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is Enclave?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A free, open-source Rust library implementing ML-KEM, the post-quantum key-encapsulation mechanism standardised in FIPS 203, with the ML-KEM-512, ML-KEM-768 and ML-KEM-1024 parameter sets."
      }
    },
    {
      "@type": "Question",
      "name": "Which parameter set should I use?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "ML-KEM-768, security category 3, is the default. ML-KEM-512 has smaller keys at category 1, and ML-KEM-1024 reaches category 5. All three share one API."
      }
    },
    {
      "@type": "Question",
      "name": "Is it FIPS 140-3 validated?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No. Passing the FIPS 203 test vectors is not a FIPS 140-3 validation, which applies to a whole cryptographic module."
      }
    },
    {
      "@type": "Question",
      "name": "Does it work without the standard library?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. With default features turned off, the core builds for no_std targets that provide alloc. You pass in your own random-number generator."
      }
    },
    {
      "@type": "Question",
      "name": "Can I use it from JavaScript?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes, through the WebAssembly bindings crate, which wraps ML-KEM-768."
      }
    },
    {
      "@type": "Question",
      "name": "What does it cost, and under which licence?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Nothing. Enclave is free software under the MIT licence."
      }
    }
  ]
}
</script>
