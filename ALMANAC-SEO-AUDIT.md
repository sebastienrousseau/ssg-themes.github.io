# Almanac SEO content review

Scope: the locally generated Almanac demonstration, reviewed on 14 December
2026. Scores are editorial judgements, not Google scores or guarantees of
rankings. Each pillar is rated from 1 to 5: search intent and completeness (I),
originality and information gain (O), accuracy and freshness (A), readability
and structure (R), and on-page SEO and user experience (U). The user experience
scores are provisional until live-device and field performance data are available.

| Page | I | O | A | R | U | Total |
| --- | -: | -: | -: | -: | -: | -: |
| Featured page | 4 | 3 | 4 | 5 | 4 | 20/25 |
| About | 4 | 3 | 4 | 5 | 4 | 20/25 |
| Archive | 4 | 3 | 4 | 5 | 4 | 20/25 |
| Dated entry | 4 | 4 | 4 | 4 | 4 | 20/25 |
| A clear plan for today | 4 | 4 | 4 | 4 | 4 | 20/25 |
| Begin with a small task | 4 | 4 | 4 | 4 | 4 | 20/25 |
| Notice one good thing | 4 | 4 | 4 | 4 | 4 | 20/25 |
| Make tomorrow easier | 4 | 4 | 4 | 4 | 4 | 20/25 |
| Daily practice | 4 | 4 | 4 | 4 | 4 | 20/25 |
| Write down the thought | 4 | 4 | 4 | 4 | 4 | 20/25 |

The 404 page is excluded because it is not an indexable content page.

## Evidence and remaining work

- All ten generated content pages have distinct titles, descriptions, one H1,
  and a canonical URL. The internal links and homepage collection fragments
  checked against the local output resolve.
- The homepage title and description describe the sample publication; the
  About page explains that it is a theme demonstration. A production publisher
  should still adapt the copy and canonical domain for its own audience.
- The archive now explains its groupings, and reflections link to related entries.
  The reflections include original exercises, specific examples and questions, but they remain
  short sample entries rather than first-hand research or comprehensive guides.
  The dated page now has a distinct subject; the featured page links to its full
  reflection. A production publisher should still assess indexing and canonical
  URLs against their own content and audience.
- The installation instructions were tested from the theme archive with ssg
  0.0.77 on Linux. Other platforms and production hosting remain unverified.
- The local homepage passed responsive, semantic, axe, painted-contrast,
  reflow, focus and composition checks. These tests do not prove universal
  accessibility or field performance. The gradient check measured no text
  over a gradient or photograph; text is placed on opaque surfaces.
- The live site, Search Console, Bing, Ahrefs, engagement and Core Web Vitals
  were not available for this local review.

## H&U checker results

On 14 December 2026, the H&U checker was run on the local demo's main text.
Headings and lists were represented as Markdown; navigation and footer were
excluded. No target keyword was supplied, so these are content checks rather
than keyword-specific SEO scores. This semantic-text run supersedes an earlier
run that did not preserve list markers.

| Page | H&U score |
| --- | ---: |
| Featured page | 80/100 |
| About | 84/100 |
| Archive | 73/100 |
| Dated entry | 78/100 |
| A clear plan for today | 75/100 |
| Begin with a small task | 82/100 |
| Notice one good thing | 79/100 |
| Make tomorrow easier | 77/100 |
| Daily practice | 81/100 |
| Write down the thought | 79/100 |

The checker rewards headings and readability but assigns low depth scores to
these short pages. Its heuristic counts archive navigation labels in its text
analysis, so the archive score should be interpreted with the page's navigation
purpose in mind. A tool score is not a ranking prediction or proof of accuracy.
The scores do not replace the five-pillar editorial review above.

For the editorial benchmark, Google recommends original, helpful content that
satisfies a reader's purpose: [Google Search Central](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).
A sampled comparison is [The Finger Bowl's daily reflection journal](https://thefingerbowl.com/tools/daily-journal),
which offers prompts and an interactive journal; it is a different product,
not evidence of Almanac's ranking.
