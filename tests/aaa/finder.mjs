// SPDX-License-Identifier: Apache-2.0 OR MIT
/* The gallery's search does what it says, in both languages: words, a
 * category, a tag and a colour narrow the list, the address keeps the
 * choice, and clearing brings every theme back. Without JavaScript the
 * whole list shows and the finder does not. */
import { chromium } from '@playwright/test';
import { HERMETIC } from '../hermetic.mjs';
import { BASE } from './pages.mjs';

const WORDS = { '/': 'FURNITURE shop', '/fr/': 'mobilier' };
const browser = await chromium.launch(HERMETIC);
const failures = [];
const expect = (what, got, wanted) => {
  if (String(got) !== String(wanted)) failures.push(`${what}: ${got}, expected ${wanted}`);
};
const shown = (page) => page.$$eval('#cards .card:not([hidden])', (cards) => cards.map((card) => card.dataset.tileId));

for (const [home, words] of Object.entries(WORDS)) {
  const page = await browser.newPage();
  await page.goto(BASE + home);
  const all = await shown(page);
  await page.fill('#find-q', words);
  expect(`${home} "${words}"`, await shown(page), 'ecommerce');
  await page.fill('#find-q', 'zzz');
  expect(`${home} no match`, (await shown(page)).length, 0);
  expect(`${home} no match says so`, await page.textContent('#finder-count'), await page.getAttribute('#finder-count', 'data-none'));
  await page.click('#finder-reset');
  expect(`${home} cleared`, await shown(page), all);
  expect(`${home} cleared address`, new URL(page.url()).search, '');

  for (const chip of await page.$$('.sc-filter-chip')) {
    await chip.click();
    expect(`${home} ${await chip.getAttribute('data-value')}`, (await shown(page)).length, await chip.$eval('.chip-count', (e) => e.textContent));
  }
  await page.goto(`${BASE}${home}?category=finance&colour=nonsense`);
  expect(`${home} shared address`, await shown(page), 'banking,investment,payments');
  for (const field of ['tag', 'colour']) {
    await page.goto(BASE + home);
    for (const value of await page.$$eval(`#find-${field} option[value]:not([value=""])`, (list) => list.map((o) => o.value))) {
      await page.selectOption(`#find-${field}`, value);
      if (!(await shown(page)).length) failures.push(`${home} ${field} ${value}: finds nothing`);
    }
  }
  await page.close();

  const plain = await (await browser.newContext({ javaScriptEnabled: false })).newPage();
  await plain.goto(BASE + home);
  expect(`${home} without JavaScript`, await plain.locator('#cards .card:visible').count(), all.length);
  expect(`${home} finder without JavaScript`, await plain.locator('#finder').isVisible(), false);
}
await browser.close();
for (const failure of failures) console.log(`FAIL finder: ${failure}`);
console.log(`finder: ${Object.keys(WORDS).length} languages, ${failures.length} failure(s)`);
process.exit(failures.length ? 1 : 0);
