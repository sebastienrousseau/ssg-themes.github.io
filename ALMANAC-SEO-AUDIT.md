# Almanac SEO content review

Reviewed 15 December 2026. Scope: the ten indexable pages in the locally built
Almanac theme at `ffd00ba`; the publicly deployed site was checked separately.
Almanac is a theme demonstration, so the assessment considers both people
looking for a reflection and people evaluating a theme. The 404 page is not
scored as an indexable content page.

These scores are editorial judgements, not Google scores, evidence of rankings,
or guarantees of traffic. Each pillar is scored from 1 to 5: intent and
completeness (I), originality and information gain (O), accuracy and freshness
(A), readability and structure (R), and on-page SEO and UX (U). A 5 requires
strong evidence for the page's purpose, not a target word count. The UX score
is provisional: field performance, indexing and visitor behaviour have not
been verified. The common sitemap defect below also limits this pillar.

| Page | I | O | A | R | U | Total | H&U /100 |
| --- | -: | -: | -: | -: | -: | -: | -: |
| [Featured](/almanac/) | 4 | 3 | 4 | 5 | 3 | 19 | 80 |
| [About](/almanac/about/) | 4 | 3 | 5 | 5 | 3 | 20 | 84 |
| [Archive](/almanac/archive/) | 4 | 3 | 4 | 4 | 3 | 18 | 73 |
| [When plans change](/almanac/2026-01-12/) | 4 | 3 | 4 | 5 | 3 | 19 | 78 |
| [Make a clear plan](/almanac/q/a-clear-plan-for-one-day-beats-a-vague-plan-for-a-year/) | 4 | 3 | 4 | 5 | 3 | 19 | 75 |
| [Begin with a small task](/almanac/q/begin-with-the-smallest-useful-task-momentum-is-easier-to-keep/) | 5 | 3 | 4 | 5 | 3 | 20 | 82 |
| [Notice one good thing](/almanac/q/end-the-day-by-naming-one-thing-that-went-well-however-small/) | 4 | 3 | 5 | 5 | 3 | 20 | 79 |
| [Make tomorrow easier](/almanac/q/leave-the-desk-tidy-for-the-person-you-will-be-tomorrow/) | 4 | 3 | 5 | 5 | 3 | 20 | 77 |
| [Daily practice](/almanac/q/ten-quiet-minutes-every-day-will-outlast-one-loud-hour-every/) | 4 | 3 | 3 | 5 | 3 | 18 | 80 |
| [Write down the thought](/almanac/q/write-it-down-a-thought-kept-on-paper-can-wait-for-you/) | 4 | 3 | 5 | 5 | 3 | 20 | 79 |

## What would improve each page

- **Featured:** The design communicates calm and the links expose the archive.
  Make the theme demonstration clearer above the fold and explain what a visitor
  can explore or use; the page currently reads like a finished publication.
- **About:** The page honestly identifies the sample and gives a download and
  setup link. Add a concise, specific explanation of whom the theme serves and
  what makes its reading and archive experience distinctive.
- **Archive:** The categories and links are useful, but there is little guidance
  for choosing an entry beyond time of day. Introduce each group with the reader's
  likely need and distinguish the dated journal entry more clearly.
- **When plans change:** The three-step reset is useful. A second example for a
  different constraint would make the advice more adaptable and distinctive.
- **Make a clear plan:** The three-line exercise is actionable. Show how to
  choose between competing commitments, not only how to record one outcome.
- **Begin with a small task:** Concrete starting actions match the page's intent.
  Add a helpful way to choose a starting action when several tasks feel urgent.
- **Notice one good thing:** The page allows difficult days and avoids promising
  a wellbeing outcome. A second non-work example could make it more inclusive.
- **Make tomorrow easier:** The shared-table example usefully broadens the
  advice. Include a digital-workspace handover for readers without a fixed desk.
- **Daily practice:** The headline makes an absolute comparison that the page
  does not establish. Rephrase it as an invitation or qualify the comparison;
  offer an example of adapting a practice when a routine is interrupted.
- **Write down the thought:** The capture example and review steps are clear.
  Explain when a private note is preferable and how to avoid accumulating a
  list that is never reviewed.

These opportunities should be judged against the purpose of a short theme
sample. Do not inflate the pages merely to chase a score. The examples are
editorial prompts, not evidence of first-hand research or measured outcomes.

## Technical and live findings

- The local build has ten unique titles and descriptions, one H1 per content
  page, absolute canonicals, and no missing `alt` attribute on HTML images.
  Banner photographs are decorative CSS backgrounds, so they do not have alt
  text. The internal links and fragments checked in the local build resolve.
- The local Almanac sitemap lists ten content URLs, but its `lastmod` data is
  unreliable: two entries are empty, and some values precede the associated
  source page's stated publication date. For example, the archive has source
  date `2026-01-17` but sitemap `lastmod` `2026-01-13`. Investigate generator
  association of dates to URLs and omit `lastmod` until it can be supplied
  accurately. A publication date alone does not establish a last-modified date.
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
and no target keyword was provided. The checker reported 73 to 84 out of 100.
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
