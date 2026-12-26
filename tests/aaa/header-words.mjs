// SPDX-License-Identifier: Apache-2.0 OR MIT
/* No header may break a word in two. The reset lets any word break, so a
 * row that is a little too narrow does not overflow, which reflow.mjs would
 * catch: it folds "Services" into "Service" and "s". Every home page is
 * measured in both languages at the widths between tablet and desktop.
 *
 * The themes use the reader's own system font, so each page is measured in
 * this machine's and again in DejaVu Sans, the widest a Linux reader gets.
 * Then the text spacing of WCAG 1.4.12 is added: whole words may take a second
 * line, but the page may not scroll sideways. */
import { chromium } from '@playwright/test';
import { HERMETIC } from '../hermetic.mjs';
import { BASE, PAGES } from './pages.mjs';

const WIDTHS = [900, 960, 1025, 1060, 1100, 1160, 1200, 1240, 1280, 1366, 1440];
const WIDE = '* { font-family: "DejaVu Sans", Verdana, sans-serif !important; }';
const SPACED = '* { line-height: 1.5 !important; letter-spacing: 0.12em !important; word-spacing: 0.16em !important; }';
const homes = PAGES.filter((path) => /^\/(?:[a-z-]+\/)?(?:fr\/)?$/.test(path));

const splitWords = () => {
  const split = [];
  const measure = (node) => {
    for (const word of node.data.matchAll(/\S+/g)) {
      const range = document.createRange();
      range.setStart(node, word.index);
      range.setEnd(node, word.index + word[0].length);
      const rows = [...range.getClientRects()].filter((r) => r.width > 1).map((r) => Math.round(r.top));
      if (new Set(rows).size > 1) split.push(word[0]);
    }
  };
  for (const item of document.querySelectorAll('header a, header button')) {
    if (!item.offsetParent) continue;
    const texts = document.createTreeWalker(item, NodeFilter.SHOW_TEXT);
    while (texts.nextNode()) measure(texts.currentNode);
  }
  return [...new Set(split)];
};

/* In each font the page is measured with and without the wider spacing. */
const CASES = [['system font', ''], ['wide font', WIDE], ['system font, spaced', SPACED], ['wide font, spaced', WIDE + SPACED]];

const measure = async (page, path, name) => {
  for (const width of WIDTHS) {
    await page.setViewportSize({ width, height: 900 });
    const split = await page.evaluate(splitWords);
    if (split.length && !name.includes('spaced')) failures.push(`${path} @${width} (${name}): ${split.join(', ')}`);
    const wide = await page.evaluate(() => document.documentElement.scrollWidth);
    if (wide > width + 1) failures.push(`${path} @${width} (${name}): the page is ${wide} wide`);
  }
};

const browser = await chromium.launch(HERMETIC);
const failures = [];
const queue = [...homes];
await Promise.all(Array.from({ length: 6 }, async () => {
  const page = await browser.newPage({ bypassCSP: true });
  while (queue.length) {
    const path = queue.shift();
    await page.goto(BASE + path, { waitUntil: 'load' });
    await page.addStyleTag({ content: '/* filled in for each case */' });
    for (const [name, css] of CASES) {
      await page.evaluate((text) => { [...document.querySelectorAll('style')].at(-1).textContent = text; }, css);
      await measure(page, path, name);
    }
  }
}));
await browser.close();
console.log(`header words: ${homes.length} home pages at ${WIDTHS.length} widths`);
for (const failure of failures.sort()) console.error(`  FAIL  ${failure}`);
process.exit(failures.length || !homes.length ? 1 : 0);
