// SPDX-License-Identifier: Apache-2.0 OR MIT
/* Self-test for the colour-mode control check in modes-control.mjs.
 *
 * The check decides whether a theme's light/dark/system control works, so
 * it needs evidence both ways: the sound fixture control must pass, and
 * each broken variant (fixtures/modes.html?defect=<name>) must be
 * reported. The cases are written from what the control must do, not from
 * what the check printed. */
import { chromium } from '@playwright/test';
import { HERMETIC } from '../hermetic.mjs';
import { exerciseControl, readCanvases } from './modes-control.mjs';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';

const URL = pathToFileURL(resolve('tests/aaa/fixtures/modes.html')).href;
const CASES = [
  ['', 'pass'],
  ['two-states', 'fail'], // cycles system and dark only
  ['stale-state', 'fail'], // the announced state never changes
  ['no-name', 'fail'], // the button has no accessible name
  ['small', 'fail'], // a 24px target
  ['no-persist', 'fail'], // the choice is lost on reload
  ['no-scheme', 'fail'], // says Dark, stays light
];

const browser = await chromium.launch(HERMETIC);
const wrong = [];
for (const [defect, expect] of CASES) {
  const url = defect ? `${URL}?defect=${defect}` : URL;
  const canvas = await readCanvases(browser, url);
  const ctx = await browser.newContext({ colorScheme: 'light' });
  const page = await ctx.newPage();
  await page.goto(url, { waitUntil: 'domcontentloaded' });
  const fails = await exerciseControl(page, defect || 'sound', canvas, 'light');
  await ctx.close();
  const got = fails.length ? 'fail' : 'pass';
  if (got !== expect) wrong.push(`${defect || 'sound'}: expected ${expect}, got ${got}${fails.length ? ` (${fails[0]})` : ''}`);
}
await browser.close();
if (wrong.length) {
  console.error(`modes self-test: ${wrong.length} case(s) wrong\n  ${wrong.join('\n  ')}`);
  process.exit(1);
}
console.log(`modes self-test: ${CASES.length} cases pass`);
