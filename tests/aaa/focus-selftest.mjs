// SPDX-License-Identifier: Apache-2.0 OR MIT
/* Self-test for the 2.4.11/2.4.12 hit-test in focus-probe.mjs.
 *
 * The probe decides what counts as covering a focused element, so it needs
 * evidence both ways: a link that wraps across lines in running text is not
 * covered by the words beside it, and a link under an author-placed box is
 * covered, including when the box hides only one of its line fragments.
 * The expectations live in the fixture as data-expect, written from the
 * criterion, not from what the probe printed.
 *
 * It also holds the walk's time limit (stall.mjs) to both halves of its
 * job: a frame wait that never settles and a Tab into a page whose main
 * thread is blocked each fail by name within the limit, and a step that
 * settles passes its value through. */
import { chromium } from '@playwright/test';
import { HERMETIC } from '../hermetic.mjs';
import { probeFocus } from './focus-probe.mjs';
import { within } from './stall.mjs';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';

const b = await chromium.launch(HERMETIC);
const p = await b.newPage({ viewport: { width: 320, height: 640 } });
await p.goto(pathToFileURL(resolve('tests/aaa/fixtures/focus.html')).href);
const links = await p.$$('a[data-expect]');
const wrong = [];
for (const a of links) {
  await a.focus();
  const r = await p.evaluate(probeFocus);
  const expect = await a.getAttribute('data-expect');
  const got = r && r.covering.length ? 'covered' : 'clear';
  if (got !== expect) wrong.push(`"${r ? r.txt : '?'}": expected ${expect}, got ${got} ${r ? r.covering.join(',') : ''}`);
}

// The two ways a walk step hung: a frame wait on a page that stops
// painting, and a key press into a renderer that stops answering.
const LIMIT = 1500;
const stalls = [
  ['frame wait', () => p.evaluate(() => new Promise(() => {}))],
  ['blocked Tab', async () => {
    p.evaluate(() => { for (;;) { /* never yields */ } }).catch(() => {});
    return p.keyboard.press('Tab');
  }],
];
for (const [what, step] of stalls) {
  const t0 = Date.now();
  const got = await within(step(), what, LIMIT).then(() => 'settled', (e) => e.message);
  const took = Date.now() - t0;
  if (got !== `stalled ${LIMIT / 1000}s: ${what}` || took > LIMIT + 1000) {
    wrong.push(`${what}: expected a named stall after ${LIMIT}ms, got "${got}" after ${took}ms`);
  }
}
const passed = await within(Promise.resolve(42), 'settled step', LIMIT);
if (passed !== 42) wrong.push(`settled step: expected 42 through the limit, got ${passed}`);
await b.close();

if (wrong.length) {
  console.error(`focus self-test: ${wrong.length} case(s) wrong\n  ${wrong.join('\n  ')}`);
  process.exit(1);
}
console.log(`focus self-test: ${links.length} cases and ${stalls.length + 1} time-limit cases pass`);
