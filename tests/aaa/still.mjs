// SPDX-License-Identifier: Apache-2.0 OR MIT
/* Generator holds still as its script fills in a phrase, and Dashboard as its
 * script wires the menu and the tables. Whether the script runs before or after the
 * first paint is a race, so one visit proves nothing: Lighthouse passed or
 * failed on it by luck. Twenty-four visits at each size, in both languages,
 * must record no layout shift at all. */
import { chromium } from '@playwright/test';
import { HERMETIC } from '../hermetic.mjs';
import { BASE } from './pages.mjs';

const SIZES = [{ width: 1350, height: 940 }, { width: 412, height: 823 }];
const PATHS = ['/generator/', '/generator/fr/', '/dashboard/', '/dashboard/fr/',
  '/dashboard/findings/', '/dashboard/fr/constats/', '/dashboard/servers/', '/dashboard/fr/serveurs/'];
const VISITS = 24;
const browser = await chromium.launch(HERMETIC);
const visits = SIZES.flatMap((viewport) => PATHS.flatMap((path) => Array(VISITS).fill({ viewport, path })));
const total = visits.length;
const shifts = new Map();

const watch = () => {
  window.moved = [];
  new PerformanceObserver((list) => {
    for (const { sources } of list.getEntries()) {
      for (const { node } of sources) window.moved.push(node?.id || node?.className || node?.parentElement?.className || 'unknown');
    }
  }).observe({ type: 'layout-shift', buffered: true });
};

await Promise.all(Array.from({ length: 6 }, async () => {
  while (visits.length) {
    const { viewport, path } = visits.pop();
    const page = await browser.newPage({ viewport });
    await page.addInitScript(watch);
    await page.goto(BASE + path, { waitUntil: 'load' });
    await page.waitForTimeout(300);
    for (const node of await page.evaluate(() => window.moved)) {
      const key = `${path} @${viewport.width}: ${node}`;
      shifts.set(key, (shifts.get(key) || 0) + 1);
    }
    await page.close();
  }
}));
await browser.close();
for (const [where, times] of shifts) console.log(`FAIL still: ${where} moved on ${times} visit(s)`);
console.log(`still: ${total} visits, ${shifts.size} moving element(s)`);
process.exit(shifts.size ? 1 : 0);
