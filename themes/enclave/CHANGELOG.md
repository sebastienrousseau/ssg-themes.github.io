# Changelog

## [1.0.0] - Unreleased

### Added

- Optional `label_*` keys for every interface string and a `link_prefix` key for page links, each falling back to the English default, so the French pages show French navigation, footer, mode control and form labels and link to French pages.
- A home page ordered as a product page: a dark hero on a photograph, an optional highlights strip, a three-step how-it-works section, a why-now band and optional pillars and research sections, each rendered only when its keys are set.
- Two optional layouts: `for-banks.html` (review evidence with a verify panel, evidence grid and review table) and `why.html` (a stat band, photo-and-text story rows, a dark band and article cards).
- A For banks menu panel whose first entry is "Why {{brand_name}}?".
- Optional Security, Benchmarks and FAQ menu panels, four items each, set with `nav_security_*`, `nav_benchmarks_*` and `nav_faq_*`.
- The Enclave layouts as a site-tier theme, with seventeen sample pages in English and their French translations.
- Front-matter keys for every brand value the layouts print (name, logo, links, publisher, copyright, form endpoint, menu and home page copy), listed in the README.
- A Display P3 block restating the accent and focus tokens with more chroma at unchanged luminance, so the theme passes the gallery contrast gate.
- A three-state mode control (a 44px round button), and masthead links at least 44px wide (WCAG 2.5.5).
