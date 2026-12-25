// Contrast for text whose ground is a gradient or a photograph.
//
// `audit.mjs` resolves a ground by walking ancestors and accumulating opaque
// background colours; the moment it meets a background-image there is no
// single colour to resolve, so it counts the run and skips it. Thirty-six
// runs were skipped that way, and the only record of their contrast was a
// range hand-written into a comment in `scripts/pa11y.sh` — which pa11y then
// cited to justify hiding those same elements from its own AAA run. The
// claim was measured once, by hand, and never again.
//
// This measures them from rendered pixels on every run. For each element it
// captures the same box twice, once as rendered and once with the text
// painted transparent. Pixels that differ between the two are where a glyph
// is actually drawn; the second capture gives the ground beneath each of
// them. Sampling the whole box instead would include the page showing
// through the element's rounded corners and score white-on-white as a
// failure, which is what a first attempt at this did.
import { chromium } from '@playwright/test';
import { HERMETIC } from '../hermetic.mjs';
import { PAGES } from './pages.mjs';
import { PNG } from 'pngjs';

const BASE = process.env.BASE || 'http://127.0.0.1:8732';
const SEL = [
  '.brand-mark', '.hero h1', '.hero .lead',
  // academic: text on a photograph or a gradient, which axe
  // cannot rule on and scripts/pa11y.sh therefore leaves to this gate.
  '.feat-finale .feat-eyebrow', '.feat-finale .feat-headline', '.feat-finale .feat-sub',
  '.feat-finale .pill.ghost', '.pl-topper h1', '.pl-topper .sub',
  '.pl-hero-kicker', '.pl-hero-title', '.pl-hero-desc', '.pl-hero-meta',
  '.story-hero-inner h1', '.story-hero-sub',
  '.offer-eyebrow', '.offer-headline', '.offer-card .offer-link',
  '.feat-finale .finale-ai-kicker', '.feat-finale .finale-ai-pill span',
  '.feat-finale .feat-secondary-link',
  // The v3 home hero (site v0.0.36) sits on the --signature gradient.
  '.feat-hero .feat-headline', '.feat-hero .feat-sub', '.feat-hero .feat-credentials a',
  '.feat-hero .feat-cta .pill.ghost', '.feat-hero .hero-creds',
  // The Contact note sits over the clock's glow.
  '.contact-aside-note', '.contact-aside-note a',
  // club: the crest caption, the text wordmark that stands in for a crest
  // image, and the subtitle sit on the dimmed hero
  // video (its poster when motion is reduced), which axe cannot rule on.
  '.hero .brand figcaption', '.hero .brand .wordmark', '.hero .subtitle em',
  '.feat-card-overlay .feat-eyebrow', '#paper',
  '.cs-hero h1', '.cs-hero .cs-kicker', '.cs-hero .cs-deck',
  '#closing-heading', '#close-heading',
  'header.page-head h1', 'section.closing h2',
  // research: text on a solid ground with a decorative drawing between the
  // two (`.ground`: the sky gradient, its glow and the CSS-drawn Fold). Axe
  // and the AAA audit measure the text against the solid ground; this
  // measures it against the drawing actually rendered under each glyph.
  '.ground ~ .container .eyebrow', '.ground ~ .container h1', '.ground ~ .container .lead',
  '.ground ~ .container .hero-note', '.ground ~ .container .btn-secondary',
  '.ground ~ .container .byline', '.ground ~ .container figcaption',
  '.ground ~ h2', '.ground ~ p', '.ground ~ .cta-row .btn-secondary',
  // opensource: the closing copy sits over the glow at the foot of its band.
  '.os-closing-inner > h2', '.os-closing-inner > .os-hero-lead',
  '.os-closing-inner .os-btn-ghost',
  // science: MathML operators that are only a mathematical symbol (minus,
  // sum, proportional to, floor brackets). axe gives up on them ("nonBmp")
  // before reading a colour, so pa11y hides them and this measures them.
  '.sci-equation mo', '.sci-eq mo',
];
// A colour transition on the text would fade it out over the second capture
// and leave half a glyph in the "ground": a white link on black read 2.7:1.
const HIDE = `${SEL.join(',')}{color:transparent!important;transition:none!important}`;

// Scroll-triggered reveals keep text below the fold at opacity 0, which draws
// no glyph and so was skipped without a word. Scroll the page through, then
// wait for the reveal transitions to end before anything is captured.
async function settle(page) {
  await page.evaluate(async () => {
    const frame = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
    for (let y = 0; y < document.documentElement.scrollHeight; y += innerHeight / 2) {
      scrollTo({ top: y, behavior: 'instant' });
      await frame();
    }
    // Instant: a theme with scroll-behavior: smooth would otherwise still
    // be gliding back to the top during the first capture.
    scrollTo({ top: 0, behavior: 'instant' });
    // Scroll handlers can start a transition a few frames after the scroll
    // (a header that condenses, then expands again), so wait until a whole
    // pass finds none running.
    for (let pass = 0; pass < 20; pass++) {
      await frame();
      await new Promise(r => setTimeout(r, 100));
      const running = document.getAnimations().filter(a => a instanceof CSSTransition);
      if (!running.length) break;
      await Promise.all(running.map(a => a.finished.catch(() => {})));
    }
  });
}

const lin = c => { c /= 255; return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; };
const lum = (r, g, b) => 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b);
const ratio = (a, b) => (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);

const browser = await chromium.launch(HERMETIC);
const fails = [];
let checked = 0;

for (const scheme of ['light', 'dark']) {
  // The themes enforce `style-src 'self'`, which blocks the rule injected
  // below. Bypassing CSP changes nothing about what is rendered — only
  // whether this measurement may hide the text it is measuring.
  const ctx = await browser.newContext({ colorScheme: scheme, bypassCSP: true });
  const page = await ctx.newPage();
  await page.setViewportSize({ width: 1280, height: 900 });

  for (const path of PAGES) {
    await page.goto(BASE + path, { waitUntil: 'load' });
    await settle(page);
    const runs = await page.evaluate((SEL) => {
      const out = [];
      for (const sel of SEL) {
        for (const e of document.querySelectorAll(sel)) {
          const r = e.getBoundingClientRect();
          if (r.width < 2 || r.height < 2) continue;
          const cs = getComputedStyle(e);
          if (cs.visibility === 'hidden' || cs.display === 'none') continue;
          if (!/^rgba?\(/.test(cs.color)) continue;
          const px = parseFloat(cs.fontSize), bold = parseInt(cs.fontWeight) >= 700;
          out.push({
            sel, color: cs.color,
            need: (px >= 24 || (px >= 18.66 && bold)) ? 4.5 : 7,
            // Document coordinates, captured from a full-page screenshot, so
            // text below the fold is measured where it is rendered.
            box: { x: Math.round(Math.max(0, r.x + scrollX)), y: Math.round(Math.max(0, r.y + scrollY)),
                   width: Math.round(Math.min(r.width, innerWidth - Math.max(0, r.x))),
                   height: Math.round(r.height) },
            text: e.textContent.trim().slice(0, 24),
          });
        }
      }
      return out;
    }, SEL);

    for (const run of runs) {
      if (run.box.width < 2 || run.box.height < 2) continue;
      const shown = PNG.sync.read(await page.screenshot({ clip: run.box, fullPage: true }));
      await page.addStyleTag({ content: HIDE });
      const ground = PNG.sync.read(await page.screenshot({ clip: run.box, fullPage: true }));
      await page.reload({ waitUntil: 'load' });
      await settle(page);

      const m = run.color.match(/[\d.]+/g).map(Number);
      if (m.length > 3 && m[3] < 0.999) continue;   // translucent text: not this gate's call
      const fg = lum(m[0], m[1], m[2]);
      let worst = Infinity, glyphs = 0;
      for (let i = 0; i < shown.data.length; i += 4) {
        const d = Math.abs(shown.data[i] - ground.data[i])
                + Math.abs(shown.data[i + 1] - ground.data[i + 1])
                + Math.abs(shown.data[i + 2] - ground.data[i + 2]);
        if (d < 24) continue;                     // no glyph drawn here
        // Only fully covered glyph pixels count. An antialiased edge blends
        // the glyph into whatever is beside it, and reading the "ground" at
        // a half-covered pixel reported Signal's white-on-#173b86 mark —
        // 8.6:1 — as 2.55:1, because the pixel it sampled sat on the
        // boundary between the mark and the page behind it.
        if (Math.abs(shown.data[i] - m[0]) + Math.abs(shown.data[i + 1] - m[1])
          + Math.abs(shown.data[i + 2] - m[2]) > 30) continue;
        glyphs++;
        const r = ratio(fg, lum(ground.data[i], ground.data[i + 1], ground.data[i + 2]));
        if (r < worst) worst = r;
      }
      if (!glyphs) continue;
      checked++;
      if (worst < run.need - 0.005) {
        fails.push(`${scheme} ${path} ${run.sel} "${run.text}" ${worst.toFixed(2)}<${run.need}`);
      }
    }
  }
  await ctx.close();
}
await browser.close();

console.log(`gradient-contrast: ${checked} text run(s) measured from rendered pixels`);
if (fails.length) {
  console.log(`FAIL ${fails.length}:`);
  (process.env.AAA_ALL ? fails : fails.slice(0, 25)).forEach(f => console.log('  ' + f));
  process.exit(1);
}
console.log('PASS — every run over a gradient or photograph meets its AAA threshold');
