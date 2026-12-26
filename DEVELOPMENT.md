<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Development

How to build the gallery and run every gate CI runs, on your own machine.

## Toolchain

| Tool | Version | Why |
| --- | --- | --- |
| `ssg` | exactly the one in `.github/ssg-version` | builds every theme and the showcase |
| Python | 3.11 or newer (CI uses 3.12) | build passes and gates; standard library only |
| Node.js | 22 (as in CI) | the browser gates |
| Playwright Chromium | pinned by `tests/responsive/package-lock.json` | the browser gates |

```bash
mise use -g cargo:ssg@$(cat .github/ssg-version)   # or: cargo binstall ssg@<version>
npm --prefix tests/responsive ci
npx --prefix tests/responsive playwright install chromium
```

`scripts/resolve-ssg.sh` stops the build when the `ssg` on your `PATH`
differs from the pin. Set `SSG=/path/to/ssg` to use another binary, and
`ALLOW_SSG_DRIFT=1` to build with a different version anyway.

## Build and preview

```bash
make build            # every theme and the showcase into public/
make build-<theme>    # one theme, e.g. make build-blog
make preview          # serve public/ at http://127.0.0.1:8099/
```

## Gates

`make check` runs them in this order and is what CI runs (CI also runs
Lighthouse):

| Target | Checks |
| --- | --- |
| `make test` | unit tests for the HTML rewriting scripts (`tests/unit/`) |
| `make check-structure` | manifests, layouts, translations (`scripts/validate.py`) |
| `make check-contrast` | colour tokens at WCAG AAA (`scripts/contrast.py`) |
| `make check-wordlist` | the packed Diceware lists decode byte for byte |
| `make check-copy` | reading ease (Flesch EN, Kandel-Moles FR), sentence and paragraph length, answer-first lead, no throat-clearing (`scripts/readability.py`) |
| `make check-weight` | gzipped page weight and third-party requests |
| `make check-chrome` | one header, footer and asset set per theme and locale |
| `make check-audit` | `ssg audit` over the built output |
| `make check-responsive` | 13 viewports x 2 schemes: layout, interaction, semantics, axe |
| `make check-aaa` | painted contrast, target size, reflow, focus, fonts, content first |
| `make check-readability` | `check-copy` plus the content-first browser probe (`tests/aaa/content-first.mjs`) |
| `make check-links` | internal links (linkinator) |
| `make check-pa11y` | axe and HTML_CodeSniffer at WCAG2AAA |
| `make check-schema` | JSON-LD on every page |
| `make check-seo` | titles, descriptions, languages, sitemap and duplicate text across the domain |
| `make check-seo-proof` | every indexable page rated out of ten, proved in Lean 4 (needs [`elan`](https://github.com/leanprover/elan)) |
| `make check-lighthouse` | mobile and desktop Lighthouse (not in `make check`) |

Each gate prints how much it measured, so a gate that stopped testing
anything shows as a dropped count.

## Language selector

Every theme that builds French pages shows the same language selector:
a pill toggle with the beonux `language` glyph and the current code
(EN, FR), opening a menu of "English (UK)" and "Français (France)", each
followed by its round beonux flag. Its one source is `shared/lang-switch/`
(markup with `@@SLOT@@` placeholders, a CSS block, a JS block).

- `python3 scripts/lang_switch.py sync` writes it into every bilingual
  theme: `_layouts/partials/lang-switch.html` (the glyph and flags
  inlined, minus their `<title>`, so no image request leaves the
  theme), and the marked `lang-switch:start/end` blocks at the end of
  `_layouts/styles.css` and `_layouts/main.js`. It reads the SVGs from
  `CLOUDCDN_ROOT` (`clients/beonux-icons/v1/glyphs/language.svg`,
  `flags/gb.svg`, `flags/fr.svg`), or from `--flags DIR` for flags not
  yet on CloudCDN. Edit the source and re-run it; never edit a copy.
- A theme places it with `{{> partials/lang-switch}}` (site-tier themes
  wrap it in `{{#if lang_code}}`), sets `--ap-lang-surface`,
  `--ap-lang-ink` and `--ap-lang-focus` on `.ap-lang` from its own
  tokens, outside the shared block, and may add its own placement rules
  with a more specific selector. Every page supplies `lang_code`,
  `lang_change`, `label_langs`, `en_current` and `fr_current`.
- `validate.py` (via `lang_switch.check`) fails when a theme's partial,
  CSS block or JS block differs from the source, when two themes inline
  different drawings, or when an old selector survives.
- `make check-cloudcdn` (`scripts/cloudcdn_images.py`) fails when an
  inlined glyph or flag is not byte-identical, after the same `<title>`
  removal as the header marks, to its CloudCDN master. A flag listed in
  `FLAGS_PENDING` passes while its master is not published, and fails
  once it is, until it is removed from the set; the set ends empty.

## Tests for the build scripts

Unit tests live in `tests/unit/` and use `unittest`, so they need nothing
installed. Any fix to a script that rewrites HTML gets a test that fails
without it.

## Releases

See [AGENTS.md](AGENTS.md) section 3: the next release is built on
`feat/v<next>`, `VERSION` holds its number, and its notes go in
`releases/v<next>.md` and `CHANGELOG.md`. Tags and GitHub releases are
created by the maintainer.
