// SPDX-License-Identifier: Apache-2.0 OR MIT
// The type a visitor actually sees: one family, everywhere.
//
// scripts/font_stack.py reads declarations, which is necessary and not
// sufficient. A form control does not inherit the page's font unless a
// rule says so (Chromium gives <button> and <input> `system-ui`), a
// script can set a style at run time, the generator injects chrome of its
// own (the search dialog, the gallery's back pill), and an SVG <text>
// resolves its own family. None of those is a declaration in a theme's
// stylesheet, and every one of them is something a visitor sees.
//
// So this loads every built page and reads the computed font-family of
// every element that paints text or can: anything with its own text,
// headings, navigation links, buttons, inputs, selects, textareas, code
// and inline SVG text, hidden ones included (a closed search dialog is
// still chrome the visitor will open). Each must resolve to the Skeletonic
// system stack or its mono stack, exactly. MathML keeps the browser's math
// font, as the science theme documents.
//
// It also reports, without failing, the type-scale outliers: body text
// that is not weight 400, h1-h3 outside 600-800, and display headings
// (3rem and up) whose tracking is not the shared -0.022em.
//
// FONT_PENDING lists themes another stream is changing right now. Their
// failures print as PENDING and do not fail the suite; the lead empties
// the set once those branches merge.
import { readdirSync, statSync, writeFileSync } from 'node:fs';
import { chromium } from '@playwright/test';
import { HERMETIC } from '../hermetic.mjs';
import { PAGES } from './pages.mjs';

const BASE = process.env.BASE || 'http://127.0.0.1:8732';
export const FONT_PENDING = new Set([
  'academic', 'payments', 'club', 'opensource', 'accounting', 'data',
  'specification', 'platform', 'planner', 'font', 'security',
]);

const SYSTEM = '-apple-system, system-ui, "SF Pro Text", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif';
const MONO = 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace';
export const families = (value) =>
  value.split(',').map((name) => name.trim().replace(/^["']|["']$/g, '').toLowerCase()).join(',');
const ALLOWED = new Set([families(SYSTEM), families(MONO)]);
export const allowed = (value) => ALLOWED.has(families(value));

// Runs in the page. Returns one record per distinct (family, element kind)
// outside the stacks, plus the scale outliers.
function probe() {
  const SKIP = new Set(['HEAD', 'SCRIPT', 'STYLE', 'TEMPLATE', 'NOSCRIPT', 'META', 'LINK', 'TITLE', 'BR', 'WBR', 'IMG', 'PICTURE', 'SOURCE', 'VIDEO', 'AUDIO', 'IFRAME', 'CANVAS', 'HR']);
  const ALWAYS = /^(H[1-6]|BUTTON|INPUT|SELECT|TEXTAREA|OPTION|LABEL|CODE|PRE|KBD|SAMP|A|SUMMARY|LEGEND|TH|TD|LI|P|DT|DD|FIGCAPTION|BLOCKQUOTE)$/;
  const describe = (e) => {
    let s = e.tagName.toLowerCase();
    if (e.id) s += `#${e.id}`;
    const cls = typeof e.className === 'string' ? e.className.trim().split(/\s+/).filter(Boolean).slice(0, 2) : [];
    if (cls.length) s += `.${cls.join('.')}`;
    const p = e.parentElement;
    if (p && p.tagName !== 'BODY') {
      let ps = p.tagName.toLowerCase();
      const pc = typeof p.className === 'string' ? p.className.trim().split(/\s+/)[0] : '';
      if (pc) ps += `.${pc}`;
      s = `${ps} > ${s}`;
    }
    return s;
  };
  const ownText = (e) => [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
  // Text a visitor can see the family of: every element with its own text,
  // the kinds that always carry type, and SVG text. Not MathML.
  const measured = (e) => {
    if (SKIP.has(e.tagName.toUpperCase()) || e.closest('math, template, noscript')) return false;
    if (e instanceof SVGElement) return /^(text|tspan|textPath)$/.test(e.tagName);
    return e === document.body || ALWAYS.test(e.tagName) || ownText(e);
  };
  const out = { fonts: [], scale: [] };
  const seen = new Set();
  const tracking = (e, cs, size) => {
    const ls = cs.letterSpacing === 'normal' ? 0 : parseFloat(cs.letterSpacing) / size;
    if (ls > -0.015 || ls < -0.03) out.scale.push(`${describe(e)} tracking ${ls.toFixed(3)}em at ${size}px`);
  };
  // Scale outliers, visible headings once per distinct style.
  const scale = (e, cs) => {
    if (e.getClientRects().length === 0 || cs.visibility === 'hidden') return;
    const size = parseFloat(cs.fontSize);
    const weight = parseInt(cs.fontWeight, 10);
    if (e === document.body && weight !== 400) out.scale.push(`body weight ${weight}`);
    const key = `${e.tagName}|${weight}|${size}|${cs.letterSpacing}`;
    if (!/^H[1-3]$/.test(e.tagName) || seen.has(key)) return;
    seen.add(key);
    if (weight < 600 || weight > 800) out.scale.push(`${describe(e)} weight ${weight} at ${size}px`);
    if (size >= 48) tracking(e, cs, size);
  };
  for (const e of [document.body, ...document.body.querySelectorAll('*')]) {
    if (!measured(e)) continue;
    const cs = getComputedStyle(e);
    out.fonts.push([e.tagName.toLowerCase(), cs.fontFamily, describe(e), (e.textContent || e.value || '').trim().slice(0, 30)]);
    scale(e, cs);
  }
  return out;
}

const browser = await chromium.launch(HERMETIC);
const context = await browser.newContext({ colorScheme: 'light' });

// The shipped themes and the gallery itself. public/ also holds redirect
// stubs for retired themes, whose 404 pages refresh away before they can
// be measured and are nobody's chrome.
const THEMES = new Set(readdirSync('themes').filter((t) => statSync(`themes/${t}`).isDirectory()));
const GALLERY = new Set(['/', '/fr/', '/404.html', '/fr/404.html']);
const SELECTED = PAGES.filter((p) => GALLERY.has(p) || THEMES.has(p.split('/')[1]));

const report = {};
let fails = 0;
let pending = 0;
for (const path of SELECTED) {
  const key = GALLERY.has(path) ? '(gallery)' : path.split('/')[1];
  // A fresh page each time: a page can leave a navigation queued (a delayed
  // redirect, a language or mode reload) that would interrupt the next goto.
  const page = await context.newPage();
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.goto(BASE + path, { waitUntil: 'load' });
  let result;
  try {
    result = await page.evaluate(probe);
  } catch {
    // A page that navigates itself is measured where it lands, and said so.
    await page.waitForLoadState('load');
    console.log(`  note ${key}: ${path} navigated to ${page.url().replace(BASE, '')} during the probe`);
    result = await page.evaluate(probe);
  }
  await page.close();
  const { fonts, scale } = result;
  const entry = (report[key] ||= { pages: 0, fonts: {}, scale: {} });
  entry.pages += 1;
  for (const [tag, family, where, text] of fonts) {
    if (allowed(family)) continue;
    const id = `${family} :: ${where}`;
    const hit = (entry.fonts[id] ||= { family, where, tag, text, pages: [] });
    if (hit.pages.length < 3) hit.pages.push(path);
  }
  for (const line of scale) {
    const hit = (entry.scale[line] ||= []);
    if (hit.length < 2) hit.push(path);
  }
}
await browser.close();

for (const [theme, entry] of Object.entries(report).sort()) {
  const label = FONT_PENDING.has(theme) ? 'PENDING' : 'FAIL';
  for (const hit of Object.values(entry.fonts)) {
    if (label === 'FAIL') fails += 1; else pending += 1;
    console.log(`${label} ${theme}: ${hit.where} ("${hit.text}") renders in ${hit.family} on ${hit.pages.join(' ')}`);
  }
  for (const [line, pages] of Object.entries(entry.scale)) {
    console.log(`  note ${theme}: ${line} on ${pages.join(' ')}`);
  }
}
if (process.env.FONTS_REPORT) writeFileSync(process.env.FONTS_REPORT, JSON.stringify(report, null, 2));
console.log(`fonts: ${SELECTED.length} page(s); ${fails} element kind(s) outside the Skeletonic stacks` +
  (pending ? `; ${pending} more in pending themes` : ''));
if (fails) process.exit(1);
