// SPDX-License-Identifier: Apache-2.0 OR MIT
/* Captures the pictures on each theme's own gallery page: the full screen
 * in light and dark, the same page on a phone, and every element its
 * theme.json lists. Run by scripts/theme_shots.py, which encodes them.
 *
 * Beside the pictures it writes <theme>.json with the colours the home page
 * paints, largest area first, so the palette is measured and never typed. */
import { chromium } from '@playwright/test';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { HERMETIC } from '../hermetic.mjs';
import { settle } from './settle.mjs';

const BASE = process.env.BASE || 'http://127.0.0.1:8733';
const OUT = process.env.SHOT_OUT;
const THEMES = process.env.SHOT_THEMES.split(',');
const WORKERS = Number(process.env.SHOT_WORKERS || 6);
const DESKTOP = { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 };
const PHONE = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true };
const ELEMENT = { viewport: { width: 1200, height: 900 }, deviceScaleFactor: 1.5 };

/* The gallery's own "All themes" pill is not part of the theme. */
const HIDE_PILL = '.ssg-return-nav { display: none !important; }';

async function open(browser, path, options, scheme = 'light') {
  const page = await browser.newPage({ ...options, colorScheme: scheme, reducedMotion: 'reduce', bypassCSP: true });
  const response = await page.goto(`${BASE}/${path}`, { waitUntil: 'load' });
  if (!response || response.status() !== 200) throw new Error(`${path}: HTTP ${response?.status()}`);
  await page.addStyleTag({ content: HIDE_PILL });
  await settle(page);
  return page;
}

/* Scroll the section that holds the heading to just under a sticky header.
 * A wrapper with `display: contents` has no box, so the climb ends there. */
async function frame(page, heading) {
  const found = await page.evaluate(async (wanted) => {
    const text = (n) => n.textContent.replace(/\s+/g, ' ').trim();
    const node = [...document.querySelectorAll('main h1, main h2, main h3')].find((h) => text(h).startsWith(wanted));
    if (!node) return false;
    for (const img of document.images) img.loading = 'eager';
    let box = node;
    const height = (n) => n.getBoundingClientRect().height;
    while (box.parentElement.tagName !== 'MAIN' && height(box.parentElement) > 0
      && height(box.parentElement) < innerHeight * 1.6) box = box.parentElement;
    const bar = [...document.querySelectorAll('header, nav')].filter((n) => ['sticky', 'fixed'].includes(getComputedStyle(n).position))
      .reduce((most, n) => Math.max(most, n.getBoundingClientRect().height < 200 ? n.getBoundingClientRect().height : 0), 0);
    const r = box.getBoundingClientRect();
    scrollTo({ top: Math.max(0, r.top + scrollY - bar), behavior: 'instant' });
    await Promise.all([...document.images].map((img) => img.decode().catch(() => {})));
    await new Promise((done) => setTimeout(done, 500));
    return true;
  }, heading);
  if (!found) throw new Error(`no heading starts with "${heading}"`);
}

/* Colours by painted area: every visible box's background, and the ink of
 * text, which covers far less. sRGB hex, opaque colours only. */
const palette = (page) => page.evaluate(() => {
  const context = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
  const hex = (css) => {
    context.clearRect(0, 0, 1, 1); context.fillStyle = css; context.fillRect(0, 0, 1, 1);
    const [r, g, b, a] = context.getImageData(0, 0, 1, 1).data;
    return a < 250 ? null : `#${[r, g, b].map((v) => v.toString(16).padStart(2, '0')).join('')}`;
  };
  const grounds = {}; const inks = {};
  const add = (bag, colour, area) => { if (colour) bag[colour] = Math.round((bag[colour] || 0) + area); };
  for (const node of document.querySelectorAll('body, body *')) {
    const r = node.getBoundingClientRect(); const style = getComputedStyle(node);
    if (r.width < 8 || r.height < 8 || style.visibility === 'hidden') continue;
    add(grounds, hex(style.backgroundColor), r.width * r.height);
    const own = [...node.childNodes].filter((n) => n.nodeType === 3).map((n) => n.textContent.trim()).join('');
    if (own) add(inks, hex(style.color), own.length * parseFloat(style.fontSize) ** 2 / 2);
  }
  const sorted = (bag) => Object.entries(bag).sort((a, b) => b[1] - a[1]).slice(0, 24);
  return { grounds: sorted(grounds), inks: sorted(inks) };
});

async function capture(browser, theme) {
  const dir = `${OUT}/${theme}`;
  mkdirSync(dir, { recursive: true });
  const shoot = async (name, path, options, { scheme, heading, colours } = {}) => {
    const page = await open(browser, path, options, scheme);
    try {
      if (heading) await frame(page, heading);
      await page.screenshot({ path: `${dir}/${name}.png` });
      if (colours) writeFileSync(`${dir}/palette.json`, JSON.stringify(await palette(page)));
    } finally { await page.close(); }
  };
  await shoot('screen', `${theme}/`, DESKTOP, { colours: true });
  await shoot('screen-dark', `${theme}/`, DESKTOP, { scheme: 'dark' });
  await shoot('phone', `${theme}/`, PHONE);
  await shoot('phone-dark', `${theme}/`, PHONE, { scheme: 'dark' });
  const { elements } = JSON.parse(readFileSync(`themes/${theme}/theme.json`, 'utf8'));
  for (const [i, element] of elements.entries()) {
    const path = `${theme}/${element.page ? `${element.page}/` : ''}`;
    await shoot(`element-${i + 1}`, path, ELEMENT, { heading: element.heading });
  }
  console.log(`  ${theme}: ${4 + elements.length} pictures`);
}

const browser = await chromium.launch(HERMETIC);
const failures = [];
const queue = [...THEMES];
await Promise.all(Array.from({ length: WORKERS }, async () => {
  while (queue.length) {
    const theme = queue.shift();
    await capture(browser, theme).catch((error) => failures.push(`${theme}: ${error.message.split('\n')[0]}`));
  }
}));
await browser.close();
for (const failure of failures) console.error(`  FAIL  ${failure}`);
process.exit(failures.length ? 1 : 0);
