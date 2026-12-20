// SPDX-License-Identifier: Apache-2.0 OR MIT
/* Known-answer check for content-first.mjs: one fixture plants every fault
   the probe looks for, the other is a correct page that must pass clean. A
   gate never run against an answer you already know is not evidence. */
import { chromium } from '@playwright/test';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { HERMETIC } from '../hermetic.mjs';
import { contexts, measurePage } from './content-first.mjs';

const EXPECT = [
  ['structure', '2 <h1> in <main>'],
  ['order', 'aside.related comes before the h1'],
  ['fold', 'h1 spans'],
  ['type', 'p.small 14px/1.20'],
  ['overlay', 'fixed div.cookie-wall'],
  ['nojs', 'opening paragraph is hidden without JavaScript'],
];
const url = (name) => pathToFileURL(resolve(`tests/aaa/fixtures/${name}`)).href;

const browser = await chromium.launch(HERMETIC);
const ctx = await contexts(browser);
const bad = [...(await measurePage(ctx, url('content-first-bad.html'))).keys()];
const good = [...(await measurePage(ctx, url('content-first-good.html'))).keys()];
await browser.close();

const fails = EXPECT.filter(([rule, marker]) => !bad.some((k) => k.startsWith(`${rule}: `) && k.includes(marker)))
  .map(([rule, marker]) => `expected a "${rule}" naming ${marker}`);
fails.push(...good.map((k) => `the correct page was flagged: ${k}`));
console.log(`content-first selftest: ${bad.length} fault(s) found on the planted fixture`);
for (const k of bad) console.log(`   ${k}`);
if (fails.length) { console.log('FAIL:'); fails.forEach((f) => console.log(`  ${f}`)); process.exit(1); }
console.log('PASS — every planted fault detected, the correct page not flagged');
