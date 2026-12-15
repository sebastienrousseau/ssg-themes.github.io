# Almanac SEO content review

Reviewed 15 December 2026 after the content and sitemap changes on
`feat/v0.0.7`, with additional homepage and archive copy prepared in the
follow-up preview. Scope: the ten indexable pages in the locally built Almanac
theme; the publicly deployed site was checked separately.
Almanac is a theme demonstration, so the assessment considers both people
looking for a reflection and people evaluating a theme. The 404 page is not
scored as an indexable content page.

These scores are editorial judgements, not Google scores, evidence of rankings,
or guarantees of traffic. Each pillar is scored from 1 to 5: intent and
completeness (I), originality and information gain (O), accuracy and freshness
(A), readability and structure (R), and on-page SEO and UX (U). A 5 requires
strong evidence for the page's purpose, not a target word count. The UX score
is provisional: field performance, indexing and visitor behaviour have not
been verified. The public deployment still needs verification.

| Page | I | O | A | R | U | Total | H&U /100 |
| --- | -: | -: | -: | -: | -: | -: | -: |
| [Featured](/almanac/) | 5 | 3 | 4 | 5 | 4 | 21 | 77 |
| [About](/almanac/about/) | 5 | 4 | 5 | 5 | 4 | 23 | 85 |
| [Archive](/almanac/archive/) | 5 | 3 | 4 | 5 | 4 | 21 | 72 |
| [When plans change](/almanac/2026-01-12/) | 4 | 4 | 4 | 5 | 4 | 21 | 78 |
| [Make a clear plan](/almanac/q/a-clear-plan-for-one-day-beats-a-vague-plan-for-a-year/) | 5 | 4 | 4 | 5 | 4 | 22 | 81 |
| [Begin with a small task](/almanac/q/begin-with-the-smallest-useful-task-momentum-is-easier-to-keep/) | 5 | 4 | 4 | 5 | 4 | 22 | 83 |
| [Notice one good thing](/almanac/q/end-the-day-by-naming-one-thing-that-went-well-however-small/) | 5 | 3 | 5 | 5 | 4 | 22 | 80 |
| [Make tomorrow easier](/almanac/q/leave-the-desk-tidy-for-the-person-you-will-be-tomorrow/) | 5 | 3 | 5 | 5 | 4 | 22 | 75 |
| [Daily practice](/almanac/q/ten-quiet-minutes-every-day-will-outlast-one-loud-hour-every/) | 5 | 3 | 4 | 5 | 4 | 21 | 78 |
| [Write down the thought](/almanac/q/write-it-down-a-thought-kept-on-paper-can-wait-for-you/) | 5 | 4 | 5 | 5 | 4 | 23 | 84 |

## Changes made and remaining editorial work

- The featured page identifies Almanac as a journal theme, explains its
  reflections and prompts, and links directly to the theme download. About
  explains who it is for. The archive describes what each group helps the
  reader do and offers a way to use its questions. These homepage and archive
  refinements are in the follow-up preview.
- The dated entry adds an example for a change in energy. The planning and
  small-task entries address competing commitments and people waiting for a
  response. The evening reflection adds a non-work example; the desk entry adds
  a digital handover.
- The daily-practice headline no longer presents an unsupported comparison as
  fact, and its text shows how to adapt when a routine is interrupted. The
  thought-capture page adds privacy and review guidance.
- The examples are editorial prompts. They do not establish first-hand
  research, demonstrate measured outcomes, or guarantee search performance.
  Editorial scores reflect the revised pages and remain provisional. None is
  asserted to be 25/25. Avoid adding filler merely to raise a checker score.

## Technical and live findings

- The local build has ten unique titles and descriptions, one H1 per content
  page, absolute canonicals, and no missing `alt` attribute on HTML images.
  Banner photographs are decorative CSS backgrounds, so they do not have alt
  text. The internal links and fragments checked in the local build resolve.
- The sitemap step now derives the ten URLs from indexable canonical pages and
  omits `lastmod` because the generator can produce empty or misassociated
  dates. The gallery build and a fresh build from the downloaded theme both
  produced ten URLs and no unverified dates. The standalone README includes the
  required sitemap step. Reliable significant-change dates can be added later.
- At the time of this review, the public Almanac sitemap contained an empty
  `urlset`, and the public pages still showed the older Your Almanac content.
  The newer main-branch deployment was in progress. Recheck the live pages and
  sitemap after the [deployment run](https://github.com/sebastienrousseau/ssg-themes.github.io/actions/runs/49616678971)
  finishes. An empty sitemap does not by itself prove pages are unindexed.
- Previous local browser checks exercised 11 pages at five viewport widths in
  light and dark modes and verified the ten search destinations. This is not
  field data, universal accessibility conformance, or a ranking measurement.
- Search Console, Bing Webmaster Tools, Ahrefs and analytics data were not
  available in this review. Clicks, impressions, query intent, indexing,
  conversions, engagement and field Core Web Vitals remain unverified.

## H&U method and limitations

On 15 December 2026, the [H&U Content Quality Checker](https://hnusolutions.com/content-quality-checker/)
was run against the locally rendered main content of each page. Headings and
list items were represented as Markdown. Navigation and footer were excluded,
and no target keyword was provided. After the revisions the checker reported 72 to 85 out of 100. The homepage
and archive were rechecked against the follow-up preview; the other page
results are from the preceding local build.
Its text heuristics count short archive navigation labels as sentence fragments
and reward length, so its depth and sentence scores should not be mistaken for
search rankings or an instruction to add filler. The five-pillar scores above
are independent editorial judgements.

The sampled comparison [The Finger Bowl's daily reflection journal](https://thefingerbowl.com/tools/daily-journal)
provides four prompts and a private interactive journal. It shows an additional
way to satisfy reflection intent; its product differs from this static theme,
and this review does not establish either site's search ranking.

Google recommends [people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
and explicitly says it has no preferred word count. Google also recommends
[descriptive page titles](https://developers.google.com/search/docs/appearance/title-link),
[useful descriptions](https://developers.google.com/search/docs/appearance/snippet),
and [accurate sitemap modification dates](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).
