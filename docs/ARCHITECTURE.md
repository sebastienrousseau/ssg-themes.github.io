<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Architecture

The repository turns thirty theme folders into thirty demos and one gallery.

```mermaid
flowchart LR
  A[themes/*] -->|ssg build| B[public/*: demos]
  B --> C[post-build scripts]
  C --> D[taxonomy.py reads tags]
  E[theme.json] --> F[gallery_pages.py]
  G[showcase/shots.json] --> F
  D --> F
  F -->|ssg build| H[public/: gallery]
  H --> I[edge_files.py]
  I --> J[Cloudflare Workers]
```

## Parts

| Part | Role |
| :--- | :--- |
| `themes/<name>/` | One theme: layouts, English and French content, manifests |
| `showcase/` | The gallery's layouts, styles, script, wording and picture list |
| `config/taxonomy.json` | The categories, and the rule that proves each tag |
| `scripts/build.sh` | Builds each theme, repairs known generator faults, builds the gallery |
| `showcase/copy/` | The words written for each theme's page, in both languages |
| `scripts/index_policy.py` | Keeps the demos' thin sample pages out of search |
| `scripts/seo_facts.py`, `.github/lean/` | Measures every indexable page, and proves its score |
| `scripts/gallery_pages.py` | Writes the list and a page per theme, in both languages |
| `scripts/edge_files.py` | Writes the redirects and checks the host's limits |
| `scripts/validate.py` | Checks the sources before a build |
| `tests/unit/` | Tests of the scripts |
| `tests/responsive/`, `tests/aaa/` | Browser tests of the built pages |
| `worker/notFound.js`, `wrangler.jsonc` | Hosting |

## Rules that hold it together

- A fact has one source. The gallery, the README and `llms.txt` all take a
  theme's description from its `theme.json`.
- A tag is never typed in. It is read from the demo each time the site is built.
- Pictures are not stored here. They are published on cloudcdn.pro under a name
  that carries their hash, and `showcase/shots.json` records those names.
- `public/` is output. A fault there is fixed in the theme or the script.
