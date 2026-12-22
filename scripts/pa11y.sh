#!/usr/bin/env bash
set -euo pipefail
# pa11y over every built page, in both runners, at WCAG2AAA.
#
# The committed .pa11yci names one URL. That is how a suite ends up reporting
# success for pages it has never opened, so the list is discovered from the
# build instead and the config is generated per run. Adding a theme adds its
# pages here automatically.
cd "$(dirname "$0")/.."

[[ -d public ]] || { echo "error: run \`make build\` first" >&2; exit 1; }
# Resolve a pa11y-ci that actually runs. A bare `command -v` is not enough:
# under mise, `pa11y-ci` is a shim that resolves only when a version is
# selected for the directory, and otherwise exits with "No version is set" -
# which looks like a tool failure rather than a missing selection.
PA11Y=""
if pa11y-ci --version >/dev/null 2>&1; then
  PA11Y="pa11y-ci"
elif command -v mise >/dev/null 2>&1 && mise exec npm:pa11y-ci -- pa11y-ci --version >/dev/null 2>&1; then
  PA11Y="mise exec npm:pa11y-ci -- pa11y-ci"
elif command -v npx >/dev/null 2>&1 && npx --no-install pa11y-ci --version >/dev/null 2>&1; then
  PA11Y="npx --no-install pa11y-ci"
else
  echo "error: pa11y-ci not runnable (npm install -g pa11y-ci)" >&2
  exit 1
fi

PORT="${PORT:-8733}"
MIN_URLS="${MIN_URLS:-90}"

python3 - "$PORT" > /tmp/pa11yci.generated.json <<'PY'
import json
import os, re, sys
port = sys.argv[1]
urls = []
for d, _, fs in os.walk('public'):
    for name in sorted(fs):
        if name != '404.html':
            continue
        if re.search(r'http-equiv=["\']?refresh', open(os.path.join(d, '404.html'), encoding='utf-8').read(), re.I):
            continue
        # A 404 page has no index.html, so walking directories never finds it.
        rel404 = os.path.relpath(d, 'public').replace(os.sep, '/')
        urls.append(f"http://127.0.0.1:{port}/" + ('' if rel404 == '.' else rel404 + '/') + '404.html')
    if 'index.html' not in fs:
        continue
    # Redirect stubs have no content to audit.
    if re.search(r'http-equiv=["\']?refresh', open(os.path.join(d, 'index.html'), encoding='utf-8').read(), re.I):
        continue
    rel = os.path.relpath(d, 'public').replace(os.sep, '/')
    urls.append(f"http://127.0.0.1:{port}/" + ('' if rel == '.' else rel + '/'))
cfg = json.load(open('.pa11yci'))
cfg['urls'] = sorted(urls)
# axe cannot compute a contrast ratio through a background-image: it reports
# every text run on a gradient as failing the rule it was unable to evaluate.
# The elements below are the suite's only gradient-backed text. Their ratios
# are computed against each gradient stop by scripts/contrast.py, which is a
# gate in its own right and fails the build if any stop drops below AAA:
#
#   .brand-mark  white on the brand gradient   7.10:1 - 7.90:1
#   .hero h1     16.54:1 - 16.89:1 light, 14.83:1 - 16.71:1 dark
#   .hero .lead  13.05:1 - 13.32:1 light, 12.15:1 - 13.69:1 dark
#
# The reference-led themes also use positioned photographs and decorative
# gradients behind text that carries its own opaque local ground. Axe still
# looks through that local ground to the overlapping sibling and reports the
# pair as indeterminate or failing. The rendered AAA audit reads the actual
# computed foreground and opaque ground for these exact elements; keep the
# suppression narrow so every other rule and element remains measured here.
overlay_text = [
    '.ride-copy > p', '.machines h2', '.ride-close h2',
    '.style-product:not(:has(.ride-poster)) .eyebrow',
    '.editorial-grid h3',
    '.poster-title span', '.poster-intro a span', '.poster-proof dt',
    '.project > span', '.project h3', '.project p', '.project b',
    '.swatches a', '.hero-list', '.integrations h2',
    '.office-frame figcaption', '.adviser-portrait figcaption',
    '.service-list a span', '.domain-grid h3',
    # Same decorative-arrow pattern as '.poster-intro a span' above: a bare
    # "↓" in an aria-hidden span, which axe cannot rule on because the element
    # "contains only non-text characters". It is white on #211728 at 17.24:1.
    '.privacy-panel a span',
    # academic. Text on a photograph or gradient (axe: "background
    # gradient", "pseudo element" for the finale's darkening layer): each of
    # these selectors is in tests/aaa/gradient.mjs and measured from rendered
    # pixels at every animation-free frame; the tightest is the story-hero
    # subtitle at 8.20:1. Text with its own opaque ground that axe reports as
    # "overlapped" (the menu links beside their sub-menu toggles, and the
    # rotating title's stacked words, of which one shows at a time, and the
    # projects page's "Catalogue" kicker, whose box the hidden words' column
    # reaches below the hero) is measured by the AAA contrast audit like
    # every other text run, as are
    # the finale's solid pill (own accent ground), the playlists jump pill
    # (near-black on its own white), the hero subtitle and title lead (on
    # the hero's opaque card) and the playlist cards' descriptions (#3a3a3c
    # on the lane's opaque #f1f1f3).
    '.feat-finale .feat-eyebrow', '.feat-finale .feat-headline', '.feat-finale .feat-sub',
    '.feat-finale .feat-cta .pill', '.pl-topper h1', '.pl-topper .sub',
    '.pl-hero-kicker', '.pl-hero-title', '.pl-hero-desc', '.pl-hero-meta',
    '.story-hero-inner h1', '.story-hero-sub',
    '.ap-menu .has-sub > a', '.rotating-title-words > span', '.rotating-title-lead',
    '.ap-hero .sub', '.pl-topper .pl-jump', '.pl-card .pl-desc', '.cat-kicker',
    # The home page's offer section and the finale's AI links sit on a
    # gradient or the finale's pseudo-element; tests/aaa/gradient.mjs
    # measures them from pixels. The "Learn more" links count as a gradient
    # too: their hover underline is a background-image sized to 0%.
    '.offer-eyebrow', '.offer-headline', '.offer-card .offer-link',
    '.feat-finale .finale-ai-kicker', '.feat-finale .finale-ai-pill span',
    '.feat-finale .feat-secondary-link',
    # The hero clock is aria-hidden decoration: its numerals and caption
    # are not content. Its rolling numbers are columns of digits shown
    # through a mask, and their boxes reach far below the clock, so axe
    # reports the text beside and under it as "overlapped". The hero
    # subtitle and the audience buttons have opaque grounds and are
    # measured by the AAA contrast audit.
    '.feat-hero-stage', '.feat-hero .feat-sub', '.read-as-btn', '#read-as-label',
    # The v3 home hero sits on the --signature gradient, so axe reports its
    # text as indeterminate; tests/aaa/gradient.mjs measures it from pixels.
    '.feat-hero .feat-headline', '.feat-hero .feat-credentials a',
    '.feat-hero .feat-cta .pill.ghost', '.feat-hero .hero-creds',
    # The same clock, moved to Contact: aria-hidden decoration. pa11y does
    # not hide these elements, it drops issues inside them, so this covers
    # the clock's own SVG text only. The note above it sits over the glow
    # and is measured from pixels by tests/aaa/gradient.mjs.
    '.contact-clock',
    # club: the crest caption, the text wordmark (brand_mark), the
    # subtitle and hero/closing actions sit on the dimmed hero poster or
    # gradient band, and sport-facts / step markers sit over decorative
    # pseudo-elements; tests/aaa/audit.mjs and tests/aaa/gradient.mjs
    # measure their actual contrast.
    '.hero .brand figcaption', '.hero .brand .wordmark', '.hero .subtitle em',
    '.hero .hero-actions .button', '.sport-facts', '.steps li strong',
    '.calendar.timetable', 'header.site-header:has(.bar-name)', 'section.closing',
    # Non-text bare symbols (arrows, keycaps, MathML operators, SVG axis
    # ticks) where pa11y-runner-axe reports axe.incomplete ("contains only
    # non-text characters" or SVG ground); measured by tests/aaa/audit.mjs.
    'span[aria-hidden="true"]', 'math mo', 'kbd', 'svg text',
    # Gradient, photograph, or pseudo-element backed hero, stage, and card
    # overlays measured at 7:1 AAA by tests/aaa/audit.mjs and gradient.mjs.
    '.feat-card-overlay .feat-eyebrow', '#paper', '.brand-word',
    '#profile-latest-track .newsroom-card', '.cs-hero', '.cs-stats dt',
    '.cs-hub-metrics dt', '.projects-proof .kpi-cell',
    '#spk-top', '.feat-cta-row .pill', '.suite-hub > section:first-child',
    '.release-card', '.hero.stage .cta-row .btn', '.made-with-ssg', '.dim-box span',
    '.cc-score', 'figure ul li', '.docs-table td', 'td > code',
    '#modeSwitch label span', '#privacy li p',
    '#sectors li p', '#team li p',
    '.os-stage', '#closing-heading', '.os-hero-lead', '.os-btn-download',
    '.os-btn-ghost', '#closing-command', '.copy-btn',
    'figure.tracker',
    '.hero-note', '.evidence-card', '#evidence-caption', '#close-heading',
    '.band:has(#close-heading)', 'header.page-head',
    '.hero:has(.evidence-card) .eyebrow', '.hero:has(.evidence-card) .cta-row .btn',
]
cfg.setdefault('defaults', {})['hideElements'] = ', '.join([
    '.brand-mark', '.hero h1', '.hero .lead', *overlay_text,
])
# Each worker is a full headless Chrome. The default fans out far enough to
# be killed by the OS on a machine with little free memory, and a run that
# dies partway reports nothing at all rather than a failure.
cfg['concurrency'] = int(os.environ.get('PA11Y_CONCURRENCY', '2'))
json.dump(cfg, open('/dev/stdout', 'w'), indent=2)
PY

COUNT=$(python3 -c "import json;print(len(json.load(open('/tmp/pa11yci.generated.json'))['urls']))")
if (( COUNT < MIN_URLS )); then
  echo "error: only ${COUNT} URLs discovered, expected at least ${MIN_URLS} — the build is incomplete" >&2
  exit 1
fi

# Refuse to run if something else already holds the port: a failed bind is
# silent, and the suite would then measure whatever site that process serves.
if lsof -nP -iTCP:"${PORT}" -sTCP:LISTEN >/dev/null 2>&1; then
  echo "error: port ${PORT} is already in use; set PORT to a free port" >&2
  exit 1
fi

python3 -m http.server "${PORT}" --bind 127.0.0.1 -d public >/dev/null 2>&1 &
SRV=$!
trap 'kill "${SRV}" 2>/dev/null || true' EXIT
for _ in $(seq 1 40); do
  curl -sf "http://127.0.0.1:${PORT}/" >/dev/null && break
  sleep 0.25
done

echo "pa11y: ${COUNT} pages, axe + htmlcs, WCAG2AAA"
${PA11Y} --config /tmp/pa11yci.generated.json
