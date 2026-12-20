---
name: "Science"
short_name: "Science"
title: "Cite Science and reproduce a result | Science"
description: "How to cite Science in a paper with BibTeX or CITATION.cff, what to record so others can rerun your numbers, and sample work that cites it."
keywords: "cite software, bibtex, citation.cff, reproducibility, research software"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "cite"
schema: "page"
changefreq: "monthly"
eyebrow: "Cite"
headline: "Cite Science and make your results reproducible"
lead: "Citing the exact version you used gives credit to the maintainers and tells your readers which numbers to expect."
nav_cite: "true"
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

## How do I cite it?

Cite the version you used. This BibTeX entry is for 1.1.0:

```bibtex
@software{science_1_1_0,
  author  = {Example Co and contributors},
  title   = {Science: random sampling for scientific Rust},
  version = {1.1.0},
  year    = {2026},
  url     = {https://example.com/your-library/source/}
}
```

## Is there a CITATION.cff file?

Yes, at the root of the repository, so code hosts that read the Citation
File Format can offer the reference directly:

```text
cff-version: 1.2.0
message: "If you use this software, please cite it as below."
title: "Science: random sampling for scientific Rust"
version: 1.1.0
authors:
  - name: "Example Co and contributors"
repository-code: "https://example.com/your-library/source/"
license: MIT
```

## What should I record to make a result reproducible?

- The version of Science, pinned in `Cargo.lock`.
- Every seed passed to `Random::from_u64_seed`.
- The build features in `Cargo.toml`, since some change which backend runs.
- The Rust toolchain, from `rustc --version`.

The same seed gives the same sequence on every platform. When a release
changes a seeded sequence, the [changelog](/changelog/) says so, as 1.1.0
did for bounded integers.

## Who cites it?

These entries are samples that show the format. A real site lists work that
cites the library, with links to each paper.

1. Example, A. and Placeholder, B. (2026). *Quasi-Monte Carlo integration
   in Rust*. Sample Journal of Computation, 1(1).
2. Sample, C. (2026). *Seeded simulation for reproducible ecology models*.
   Example Proceedings, 12.
3. Placeholder, D. et al. (2025). *A bootstrap study with fixed seeds*.
   Sample Letters in Statistics, 4(2).
