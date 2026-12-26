<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Benchmarks

Measured on the 0.0.8 build, on 2026-12-26, with `ssg` 0.0.77. Run
`make build` and then the command named here to repeat a figure.

## Page weight

`make check-weight` adds up a page's HTML and the CSS and JavaScript it
loads, each compressed with gzip at level 9. Pictures and video are not in
these figures. Lighthouse holds their transfer size to a budget of its own.
A page may weigh 30 KB, or 45 KB in Generator, which packs its word list. A
site-tier theme declares its own budget in `theme.toml`. Figures published
before 0.0.8 were too low: the gate missed the main stylesheet and script.

| Home page | Weight | Budget |
| :--- | ---: | ---: |
| Academic | 75.6 KB | 96 KB |
| Accounting | 35.5 KB | 160 KB |
| Advisor | 23.8 KB | 30 KB |
| AI | 25.9 KB | 40 KB |
| App | 22.2 KB | 30 KB |
| Audio | 22.4 KB | 96 KB |
| Banking | 21.4 KB | 30 KB |
| Blog | 19.6 KB | 30 KB |
| CLI | 27.9 KB | 96 KB |
| Club | 22.5 KB | 30 KB |
| Consulting | 32.1 KB | 48 KB |
| Dashboard | 27.5 KB | 30 KB |
| Data | 37.7 KB | 160 KB |
| Docs | 19.7 KB | 30 KB |
| Ecommerce | 23.1 KB | 30 KB |
| Font | 22.5 KB | 96 KB |
| Generator | 40.6 KB | 45 KB |
| IDE | 22.4 KB | 30 KB |
| Investment | 22.7 KB | 30 KB |
| Opensource | 25.3 KB | 96 KB |
| Payments | 36.9 KB | 160 KB |
| Planner | 16.9 KB | 24 KB |
| Platform | 22.5 KB | 48 KB |
| Portfolio | 20.0 KB | 30 KB |
| Product | 22.7 KB | 30 KB |
| Research | 20.3 KB | 30 KB |
| SaaS | 19.8 KB | 30 KB |
| Science | 30.4 KB | 96 KB |
| Security | 17.9 KB | 64 KB |
| Specification | 25.8 KB | 32 KB |
| Gallery | 27.3 KB | 30 KB |

## Contrast

`make check-contrast` compares every pair of text and background colours the
stylesheets declare, in light and dark. All 1318 pairs pass: 7:1 for text and
3:1 for borders and focus rings. `make check-aaa` then measures the painted
pages in a browser.

## Search readiness

`make check-seo-proof` counts facts about every indexable page of the built
site and writes them as Lean 4. A page earns one point for each rule in
[`SeoRules.lean`](../.github/lean/SeoRules.lean):

1. One title, of 30 to 60 characters.
2. One description, of 110 to 160 characters.
3. One main heading, and no skipped heading level.
4. One canonical address, its own, with a language and a viewport.
5. Translations that name each other.
6. All nine social tags, in step with the page.
7. Valid structured data: it parses, uses fields schema.org gives the type, and
   has what Google requires of that type.
8. Alternative text and a size on every image.
9. Links that say where they lead, and at least one link from another page.
10. Enough to read: 350 words on a gallery page, 120 on a demo's home page and
    150 elsewhere.

All 504 pages score ten: 5,040 points of 5,040. Lean also proves that no two
pages share a title or a description, and that the sitemap lists exactly these
pages. The proof covers these rules on this build. It does not predict a rank,
and it cannot judge style: `make check-copy` measures reading ease, and a person
reads the words.

## Lighthouse

`make check-lighthouse` runs the gallery home, two theme pages and every
theme's home page three times each, on the mobile and the desktop profile.
All four categories must score 100, with a first paint under 1.8 s, the
largest paint under 2.5 s and no layout shift. A score depends on the machine
and the network, so none is quoted here.

## Build time

`make build` took 37 s for 778 pages on an AMD Ryzen AI 9 HX 370 with 24
threads, on Linux. It is one run, not an average.
