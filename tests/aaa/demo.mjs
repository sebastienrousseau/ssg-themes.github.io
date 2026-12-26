/* SPDX-License-Identifier: Apache-2.0 OR MIT
 * The still frames of the README's demo (make demo). Pictures come from a
 * CloudCDN checkout, so a release can be shown before it is published.
 *   BASE=http://127.0.0.1:8733 DEMO_OUT=dir DEMO_CDN=/path/cloudcdn.pro node demo.mjs */
import { chromium } from '@playwright/test';
import { existsSync } from 'node:fs';

const { BASE, DEMO_OUT, DEMO_CDN } = process.env;
const FRAMES = [
  ['/', 0], ['/#themes-heading', 0], ['/?category=finance#themes-heading', 0],
  ['/themes/audio/', 0], ['/themes/audio/', 0.17], ['/themes/ecommerce/', 0], ['/themes/club/', 0],
];

const browser = await chromium.launch();
const context = await browser.newContext({ viewport: { width: 1200, height: 750 }, reducedMotion: 'reduce', colorScheme: 'light' });
await context.route('https://cloudcdn.pro/**', (route) => {
  const file = `${DEMO_CDN}/clients${new URL(route.request().url()).pathname}`;
  return existsSync(file) ? route.fulfill({ path: file }) : route.abort();
});
for (const [index, [path, depth]] of FRAMES.entries()) {
  const page = await context.newPage();
  await page.goto(BASE + path);
  await page.evaluate(async (share) => {
    if (share) window.scrollTo(0, document.body.scrollHeight * share);
    for (const image of document.images) image.loading = 'eager';
    await Promise.all([...document.images].map((image) => image.decode()));
  }, depth);
  await page.waitForTimeout(200);
  await page.screenshot({ path: `${DEMO_OUT}/${index}.png` });
  await page.close();
}
await browser.close();
