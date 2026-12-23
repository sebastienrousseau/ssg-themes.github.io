import { chromium } from '@playwright/test';
import { HERMETIC } from '../hermetic.mjs';
import { BASE, PAGES } from './pages.mjs';

// 320 is the WCAG 1.4.10 reference width; 640 at 200% zoom is the same test.
const VIEWPORTS = [
  [320,568],[360,740],[375,667],[390,844],[412,915],[414,896],[768,1024],[834,1112],
  [1024,768],[1280,800],[1440,900],[1920,1080],
];
const SCHEMES = ['light','dark'];

const ensureSheets = async (p) => {
  const ok = () => p.evaluate(() => [...document.querySelectorAll('link[rel="stylesheet"]')].every(l => !!l.sheet));
  for (let k = 0; k < 3 && !(await ok()); k++) await p.reload({ waitUntil: 'load' });
  await p.evaluate(() => { for (const a of document.getAnimations()) if (a instanceof CSSTransition) a.finish(); });
};
const browser = await chromium.launch(HERMETIC);
let checks = 0; const fails = [];
for (const scheme of SCHEMES) {
  const ctx = await browser.newContext({ colorScheme: scheme });
  const page = await ctx.newPage();
  for (const path of PAGES) {
    for (const [w,h] of VIEWPORTS) {
      await page.setViewportSize({ width: w, height: h });
      await page.goto(BASE + path, { waitUntil: 'load' });
      await ensureSheets(page);
      const r = await page.evaluate(() => {
        const de = document.documentElement;
        // Decoration (inside an aria-hidden subtree) that an ancestor clips
        // inside the viewport: no one can reach or read it, so its clipped
        // part is not content lost to reflow. An SVG's masks and clip paths,
        // which getBoundingClientRect ignores, are the usual case. Clipped
        // content people read stays a fault, as below.
        const clippedDecoration = (e) => {
          if (!e.closest('[aria-hidden="true"]')) return false;
          for (let a = e.parentElement; a && a !== de; a = a.parentElement) {
            if (!/hidden|clip/.test(getComputedStyle(a).overflowX)) continue;
            const ar = a.getBoundingClientRect();
            return ar.left >= -1 && ar.right <= window.innerWidth + 1;
          }
          return false;
        };
        // Extent, not width. An element narrower than the viewport can
        // still sit outside it: a code block 385px wide inside a 414px
        // viewport reached x=426 because white-space:pre-wrap let its
        // trailing spaces hang past the content box. Testing width alone
        // reported that page as passing.
        const wide = [...document.querySelectorAll('body *')]
          .filter(e => !e.closest('#ssg-search-widget'))
          .filter(e => !clippedDecoration(e))
          .filter(e => {
            const r = e.getBoundingClientRect();
            if (!r.width && !r.height) return false;
            // Entirely off-canvas to the left: a skip link parked at -9999px
            // until focus, or a visually hidden caption. In LTR there is
            // nothing to scroll to at negative x, so this is not the
            // two-dimensional scrolling 1.4.10 is about. Anything that really
            // overflows still trips the scrollWidth check below.
            if (r.right <= 0) return false;
            // Inside its own scroll region. 1.4.10 exempts content that needs
            // two-dimensional layout - a data table, a code block - and the
            // established treatment is a scroll container around it. The page
            // itself still must not scroll sideways, which the scrollWidth
            // check below enforces. Only auto/scroll count: overflow:hidden
            // would make the overflowing part unreachable, which is a real
            // fault and stays reported.
            for (let a = e.parentElement; a && a !== document.documentElement; a = a.parentElement) {
              const ox = getComputedStyle(a).overflowX;
              if (ox === 'auto' || ox === 'scroll') return false;
            }
            return r.width > window.innerWidth + 1 ||
                   r.right > window.innerWidth + 1 ||
                   r.left < -1;
          })
          .slice(0,3)
          .map(e => {
            const r = e.getBoundingClientRect();
            const cls = typeof e.className === 'string' ? e.className : '';
            return `${e.tagName}.${cls}`.slice(0,40) +
                   ` [${Math.round(r.left)}..${Math.round(r.right)}]`;
          });
        return { scrollW: de.scrollWidth, innerW: window.innerWidth, wide };
      });
      checks++;
      if (r.scrollW > r.innerW + 1) fails.push(`${path} @${w}x${h} ${scheme}: scrollWidth ${r.scrollW} > ${r.innerW}`);
      if (r.wide.length) fails.push(`${path} @${w}x${h} ${scheme}: outside 0..${r.innerW} — ${r.wide.join(', ')}`);
    }
  }
  await ctx.close();
}
await browser.close();
console.log(`reflow: ${checks} page/viewport/scheme combinations checked`);
if (fails.length) { console.log(`FAIL ${fails.length}:`); fails.slice(0,15).forEach(f=>console.log('  '+f)); process.exit(1); }
console.log('PASS — no horizontal overflow anywhere');
