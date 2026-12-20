// SPDX-License-Identifier: Apache-2.0 OR MIT
// Content first: the page's own copy is what a visitor reaches first.
//
// scripts/readability.py reads the words; this reads the layout a browser
// paints, on every built page, at a phone (390x844) and a desktop
// (1440x900), plus once with JavaScript off:
//
//   structure   exactly one <main>, holding exactly one <h1>
//   lead        an opening paragraph follows the h1: the first <p> after
//               it in <main> with 3+ words that is not all links and not
//               folded in a closed <details> (the same rule as
//               readability.py)
//   order       the h1 and that paragraph come before any secondary block
//               in DOM order (see SECONDARY below)
//   fold        at 390x844, unscrolled, the h1 and the first line of the
//               opening paragraph sit inside the viewport, are painted
//               (opacity, visibility) and are not covered: elementFromPoint
//               at each one's centre lands on it
//   type        paragraphs of body copy in <main> (8+ words) are at least
//               16px with a line height of at least 1.5 (1.3 for
//               display-size leads of 20px and up)
//   overlay     no fixed or sticky element larger than 25% of the viewport
//               sits over the copy column (a popup, a consent wall, a tall
//               sticky band)
//   nojs        with JavaScript disabled, the h1 and the opening paragraph
//               exist, hold text and are not hidden (reveal-on-scroll
//               classes that need a script to show the copy fail here)
//
// SECONDARY is a heuristic, and its limits are deliberate: an <aside>, an
// element with role="complementary", or an element whose class or id has a
// token naming a carousel, slider, marquee, logo wall or cloud, clients or
// partners strip, newsletter or subscribe band, related or recommended
// grid, testimonials, promo, announcement, side (doc-side, side-nav),
// toc or sidebar. A token matches whole or between - and _ separators. Ignored: anything that contains the
// h1 or the opening paragraph (a layout wrapper named "with-sidebar"),
// anything inside the site <header> or a <nav> outside <main>, links,
// buttons and form controls themselves, and boxes under 5000 px²
// (a newsletter link in the menu is not a newsletter band). A secondary
// block with an unconventional class name is not seen.
//
// CONTENT_PENDING lists the themes whose rewrite has not merged yet; their
// failures print as PENDING and do not fail the suite. It is the same set as
// READABILITY_PENDING in scripts/readability.py (tests/unit/test_readability.py
// holds the two equal), and the lead empties both as each theme merges.
import { readdirSync, statSync, writeFileSync } from 'node:fs';
import { chromium } from '@playwright/test';
import { HERMETIC } from '../hermetic.mjs';

const BASE = process.env.BASE || 'http://127.0.0.1:8732';
export const CONTENT_PENDING = new Set([
  '(gallery)', 'academic', 'accounting', 'advisor', 'ai', 'app', 'audio', 'banking',
  'blog', 'cli', 'club', 'consulting', 'dashboard', 'data', 'docs', 'ecommerce',
  'font', 'generator', 'ide', 'investment', 'opensource', 'payments', 'planner',
  'platform', 'portfolio', 'product', 'research', 'saas', 'science', 'security',
  'specification',
]);
const VIEWPORTS = [
  { name: '390', width: 390, height: 844, fold: true },
  { name: '1440', width: 1440, height: 900, fold: false },
];

// Runs in the page. Shared by both probes, which receive its result as
// their second argument and the checks as their third (see run() below:
// the page's CSP forbids eval, and an expression evaluated through
// DevTools is exempt from it).
function helpers() {
  const words = (t) => (t.match(/[\p{L}\p{N}]+(?:['’-][\p{L}\p{N}]+)*/gu) || []).length;
  const SKIP = 'nav, footer, form, pre, table, [aria-hidden="true"], [hidden], .visually-hidden, .sr-only';
  const linkOnly = (p) => {
    const all = p.textContent.replace(/\s/g, '').length;
    const linked = [...p.querySelectorAll('a')].reduce((n, a) => n + a.textContent.replace(/\s/g, '').length, 0);
    return all > 0 && linked >= all;
  };
  const after = (a, b) => Boolean(a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING);
  const describe = (e) => {
    let s = e.tagName.toLowerCase();
    if (e.id) s += `#${e.id}`;
    const cls = typeof e.className === 'string' ? e.className.trim().split(/\s+/).filter(Boolean).slice(0, 2) : [];
    return cls.length ? `${s}.${cls.join('.')}` : s;
  };
  const shown = (e) => {
    for (let n = e, opacity = 1; n && n.nodeType === 1; n = n.parentElement) {
      const cs = getComputedStyle(n);
      if (cs.display === 'none' || cs.visibility === 'hidden') return false;
      opacity *= parseFloat(cs.opacity);
      if (opacity < 0.1) return false;
    }
    return e.getClientRects().length > 0;
  };
  // Folded: inside a closed <details>, below its summary.
  const folded = (p) => Boolean(p.closest('details:not([open])')) && !p.closest('summary');
  const opening = (main, h1) => [...main.querySelectorAll('p')].find((p) => after(h1, p)
    && !p.closest(SKIP) && words(p.textContent) >= 3 && !linkOnly(p) && !folded(p));
  return { words, SKIP, linkOnly, after, describe, shown, opening };
}

// The checks below run in the page, each on a context `c` the probe builds:
// { h, main, h1, lead, copy, vw, vh } where h holds the helpers above.

function checkOrder({ h, h1, copy }) {
  const SECONDARY = /^(?:.*[-_])?(carousel|slider|swiper|marquee|logo-?wall|logo-?cloud|logos|clients|partners|trusted(?:-by)?|newsletter|subscribe|related|recommend(?:ed|ations)?|testimonials?|promo|sidebar|side|toc|announce(?:ment)?)(?:[-_].*)?$/i;
  const tokens = (e) => [...(typeof e.className === 'string' ? e.className.split(/\s+/) : []), e.id].filter(Boolean);
  const chrome = (e) => (e.closest('header, nav') && !e.closest('main')) || e.matches('a, button, input, select, textarea, label');
  const named = (e) => e.matches('aside, [role="complementary"]') || tokens(e).some((t) => SECONDARY.test(t));
  const found = [...document.body.querySelectorAll('*')].filter((e) => {
    if (!named(e) || copy.some((c) => e.contains(c) || c.contains(e)) || chrome(e) || !h.shown(e)) return false;
    const r = e.getBoundingClientRect();
    return r.width * r.height >= 5000 && copy.some((c) => h.after(e, c));
  });
  const outer = found.filter((e) => !found.some((o) => o !== e && o.contains(e)));
  return outer.slice(0, 3).map((e) => ['order', `${h.describe(e)} comes before the ${h.after(e, h1) ? 'h1' : 'opening paragraph'}`]);
}

function checkFold({ h, h1, lead, vw, vh }) {
  const firstLine = (e) => {
    const range = document.createRange();
    range.selectNodeContents(e);
    return [...range.getClientRects()].find((r) => r.width > 1 && r.height > 1) || e.getBoundingClientRect();
  };
  const cover = (e, r) => {
    const x = Math.min(Math.max(r.left + Math.min(r.width / 2, 40), 1), vw - 1);
    const y = r.top + r.height / 2;
    const hit = document.elementFromPoint(x, y);
    if (!hit || hit === e || e.contains(hit) || hit.contains(e)) return null;
    // A stretched card link paints a transparent ::after over its card; the
    // point is then on the pseudo-element, outside the link's own boxes.
    const link = hit.closest('a');
    const inBox = (b) => x >= b.left && x <= b.right && y >= b.top && y <= b.bottom;
    return link && ![...link.getClientRects()].some(inBox) ? null : h.describe(hit);
  };
  const out = [];
  for (const [label, e, r] of [['h1', h1, h1.getBoundingClientRect()], ['opening paragraph', lead, lead && firstLine(lead)]]) {
    if (!e) continue;
    const where = label === 'h1' ? 'spans' : 'first line at';
    if (r.top < 0 || r.bottom > vh) out.push(['fold', `${label} ${where} ${Math.round(r.top)}-${Math.round(r.bottom)}px, viewport is ${vh}px`]);
    else if (!h.shown(e)) out.push(['fold', `${label} is not painted (opacity or visibility)`]);
    else if (cover(e, r)) out.push(['fold', `${label} is covered by ${cover(e, r)}`]);
  }
  return out;
}

function checkType({ h, main }) {
  const out = [];
  const seen = new Set();
  for (const p of main.querySelectorAll('p')) {
    if (p.closest(h.SKIP) || h.words(p.textContent) < 8 || !h.shown(p)) continue;
    const cs = getComputedStyle(p);
    const size = parseFloat(cs.fontSize);
    const ratio = (cs.lineHeight === 'normal' ? size * 1.2 : parseFloat(cs.lineHeight)) / size;
    const key = `${h.describe(p)} ${size}px/${ratio.toFixed(2)}`;
    // Body copy needs 1.5; display-size leads (20px and up) read best a
    // little tighter, so they need 1.3. Nothing below 16px passes.
    const minRatio = size >= 19.95 ? 1.295 : 1.495;
    if ((size >= 15.95 && ratio >= minRatio) || seen.has(key) || seen.size >= 3) continue;
    seen.add(key);
    out.push(['type', `${key} (min 16px/1.5, or 1.3 at 20px and up)`]);
  }
  return out;
}

function checkOverlay({ h, h1, lead, copy, vw, vh }) {
  const out = [];
  const column = (lead || h1).getBoundingClientRect();
  for (const e of document.body.querySelectorAll('*')) {
    const pos = getComputedStyle(e).position;
    if ((pos !== 'fixed' && pos !== 'sticky') || copy.some((c) => e.contains(c)) || !h.shown(e)) continue;
    const r = e.getBoundingClientRect();
    const w = Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0));
    // Sticky boxes sit in flow at the top and slide over the copy on scroll.
    const ht = pos === 'sticky' ? Math.min(r.height, vh) : Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
    if (r.left < column.right && r.right > column.left && w * ht > 0.25 * vw * vh) {
      out.push(['overlay', `${pos} ${h.describe(e)} covers ${Math.round((100 * w * ht) / (vw * vh))}% of the viewport`]);
    }
  }
  return out;
}

function probe({ fold }, h, checks) {
  const out = [];
  const mains = [...document.querySelectorAll('main')];
  if (mains.length !== 1) out.push(['structure', `${mains.length} <main> elements (expected 1)`]);
  const main = mains[0];
  const h1s = main ? [...main.querySelectorAll('h1')] : [];
  if (main && h1s.length !== 1) out.push(['structure', `${h1s.length} <h1> in <main> (expected 1)`]);
  const h1 = h1s[0];
  if (!h1) return out;
  const lead = h.opening(main, h1);
  if (!lead) out.push(['lead', 'no opening paragraph after the h1']);
  const c = { h, main, h1, lead, copy: [h1, lead].filter(Boolean), vw: innerWidth, vh: innerHeight };
  out.push(...checks.order(c), ...(fold ? checks.fold(c) : []), ...checks.type(c), ...checks.overlay(c));
  return out;
}

function nojs(_, { words, shown, opening }) {
  // Structure is the live probe's to report; here only the text matters.
  const main = document.querySelector('main') || document.body;
  const h1 = main.querySelector('h1') || document.querySelector('h1');
  if (!h1 || !words(h1.textContent)) return [['nojs', 'no h1 text without JavaScript']];
  const lead = opening(main, h1);
  const out = [];
  if (!shown(h1)) out.push(['nojs', 'h1 is hidden without JavaScript']);
  if (lead && !shown(lead)) out.push(['nojs', 'opening paragraph is hidden without JavaScript']);
  return out;
}

const CHECKS = `{ order: ${checkOrder}, fold: ${checkFold}, type: ${checkType}, overlay: ${checkOverlay} }`;
const run = (fn, arg) => `(${fn})(${JSON.stringify(arg)}, (${helpers})(), ${CHECKS})`;

async function settle(page) {
  await page.evaluate(async () => {
    await document.fonts.ready;
    scrollTo({ top: 0, behavior: 'instant' });
    const frame = () => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
    await frame();
    const finite = document.getAnimations().filter((a) => a.timeline === document.timeline
      && a.effect && Number.isFinite(a.effect.getComputedTiming().endTime));
    await Promise.race([Promise.all(finite.map((a) => a.finished.catch(() => {}))), new Promise((d) => setTimeout(d, 1500))]);
    scrollTo({ top: 0, behavior: 'instant' });
    await frame();
  });
}

async function measure(context, url, viewport, fn, arg) {
  // A fresh page each time: a page can queue a navigation (a delayed
  // redirect, a language reload) that would interrupt the next goto.
  const page = await context.newPage();
  try {
    if (viewport) await page.setViewportSize({ width: viewport.width, height: viewport.height });
    await page.goto(url, { waitUntil: 'load' });
    if (viewport) await settle(page).catch(() => {});
    try {
      return await page.evaluate(run(fn, arg));
    } catch {
      await page.waitForLoadState('load');
      console.log(`  note: ${url} navigated to ${page.url()} during the probe`);
      return await page.evaluate(run(fn, arg));
    }
  } finally {
    await page.close();
  }
}

// The two contexts every page is measured in: scripts on (reduced motion,
// so reveal transitions finish at once) and scripts off.
export async function contexts(browser) {
  return {
    live: await browser.newContext({ colorScheme: 'light', reducedMotion: 'reduce' }),
    still: await browser.newContext({ colorScheme: 'light', javaScriptEnabled: false, viewport: { width: 390, height: 844 } }),
  };
}

// Every failure on one page, as "rule: detail" -> where it was seen.
export async function measurePage({ live, still }, url) {
  const found = new Map();
  for (const vp of VIEWPORTS) {
    for (const [rule, detail] of await measure(live, url, vp, probe, { fold: vp.fold })) {
      const key = `${rule}: ${detail}`;
      found.set(key, [...(found.get(key) || []), vp.name]);
    }
  }
  for (const [rule, detail] of await measure(still, url, null, nojs, {})) found.set(`${rule}: ${detail}`, ['nojs']);
  return found;
}

async function main() {
  const { PAGES } = await import('./pages.mjs');
  const THEMES = new Set(readdirSync('themes').filter((t) => statSync(`themes/${t}`).isDirectory()));
  const GALLERY = new Set(['/', '/fr/', '/404.html', '/fr/404.html']);
  const SELECTED = PAGES.filter((p) => GALLERY.has(p) || THEMES.has(p.split('/')[1]));
  const browser = await chromium.launch(HERMETIC);
  const ctx = await contexts(browser);
  const report = {};
  let fails = 0;
  let pending = 0;
  for (const path of SELECTED) {
    const theme = GALLERY.has(path) ? '(gallery)' : path.split('/')[1];
    const label = CONTENT_PENDING.has(theme) ? 'PENDING' : 'FAIL';
    for (const [key, where] of await measurePage(ctx, BASE + path)) {
      if (label === 'FAIL') fails += 1; else pending += 1;
      console.log(`${label} ${theme}: ${path} ${key} [${where.join(',')}]`);
      (report[theme] ||= []).push({ path, failure: key, where });
    }
  }
  await browser.close();
  // One file per batch when the runner slices the pages, so no batch
  // overwrites another's report.
  const slice = process.env.AAA_SLICE ? `.${process.env.AAA_SLICE.replace('/', '-of-')}` : '';
  if (process.env.CONTENT_REPORT) writeFileSync(`${process.env.CONTENT_REPORT}${slice}.json`, JSON.stringify(report, null, 1));
  console.log(`content-first: ${SELECTED.length} page(s); ${fails} failure(s)` +
    (pending ? `; ${pending} more in pending themes` : ''));
  if (fails) process.exit(1);
}

if (import.meta.url === `file://${process.argv[1]}`) await main();
