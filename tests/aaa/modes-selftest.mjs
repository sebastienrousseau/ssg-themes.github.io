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
import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';

/* The fixture is served over loopback HTTP, as the suite serves the
   themes, not opened as a file: URL. Headless Chrome on the Linux CI
   runner did not keep a file: page's localStorage across a reload, so the
   sound control read as forgetting its choice. */
const FIXTURE = readFileSync(resolve('tests/aaa/fixtures/modes.html'));
const server = createServer((req, res) => {
  if (new URL(req.url, 'http://127.0.0.1').pathname !== '/modes.html') {
    res.writeHead(404).end();
    return;
  }
  res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' }).end(FIXTURE);
});
await new Promise((ready) => server.listen(0, '127.0.0.1', ready));
const FIXTURE_URL = `http://127.0.0.1:${server.address().port}/modes.html`;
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
  const url = defect ? `${FIXTURE_URL}?defect=${defect}` : FIXTURE_URL;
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
server.close();
if (wrong.length) {
  console.error(`modes self-test: ${wrong.length} case(s) wrong\n  ${wrong.join('\n  ')}`);
  process.exit(1);
}
console.log(`modes self-test: ${CASES.length} cases pass`);
