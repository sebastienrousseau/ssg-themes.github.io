<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Benchmarks

Measured on the 0.0.8 build, on 2026-12-26, with `ssg` 0.0.77. Run
`make build` and then the command named here to repeat a figure.

## Page weight

`make check-weight` adds up a page's HTML and the CSS and JavaScript it
loads, each compressed with gzip at level 9. Pictures and video are not in
these figures. Lighthouse holds their transfer size to a budget of its own.
A page may weigh 20 KB. A site-tier theme declares its own budget in
`theme.toml`.

| Home page | Weight | Budget |
| :--- | ---: | ---: |
| Academic | 59.4 KB | 96 KB |
| Accounting | 11.5 KB | 160 KB |
| Advisor | 10.2 KB | 20 KB |
| AI | 8.8 KB | 40 KB |
| App | 10.9 KB | 20 KB |
| Audio | 9.7 KB | 96 KB |
| Banking | 8.5 KB | 20 KB |
| Blog | 8.6 KB | 20 KB |
| CLI | 11.7 KB | 96 KB |
| Club | 10.6 KB | 20 KB |
| Consulting | 10.2 KB | 48 KB |
| Dashboard | 11.2 KB | 20 KB |
| Data | 9.8 KB | 160 KB |
| Docs | 5.8 KB | 20 KB |
| Ecommerce | 9.4 KB | 20 KB |
| Font | 7.9 KB | 96 KB |
| Generator | 11.5 KB | 20 KB |
| IDE | 11.3 KB | 20 KB |
| Investment | 10.7 KB | 20 KB |
| Opensource | 12.6 KB | 96 KB |
| Payments | 17.0 KB | 160 KB |
| Planner | 7.2 KB | 24 KB |
| Platform | 8.3 KB | 48 KB |
| Portfolio | 9.4 KB | 20 KB |
| Product | 11.0 KB | 20 KB |
| Research | 8.5 KB | 20 KB |
| SaaS | 9.2 KB | 20 KB |
| Science | 13.3 KB | 96 KB |
| Security | 9.0 KB | 64 KB |
| Specification | 9.1 KB | 32 KB |
| Gallery | 15.0 KB | 20 KB |

## Contrast

`make check-contrast` compares every pair of text and background colours the
stylesheets declare, in light and dark. All 1318 pairs pass: 7:1 for text and
3:1 for borders and focus rings. `make check-aaa` then measures the painted
pages in a browser.

## Lighthouse

`make check-lighthouse` runs the gallery home, two theme pages and every
theme's home page three times each, on the mobile and the desktop profile.
All four categories must score 100, with a first paint under 1.8 s, the
largest paint under 2.5 s and no layout shift. A score depends on the machine
and the network, so none is quoted here.

## Build time

`make build` took 37 s for 778 pages on an AMD Ryzen AI 9 HX 370 with 24
threads, on Linux. It is one run, not an average.
