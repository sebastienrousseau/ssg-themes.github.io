// SPDX-License-Identifier: Apache-2.0 OR MIT
/* The colour-mode control check, shared by modes.mjs and its self-test.
 *
 * It tests what the control does, not how it is drawn. A theme may draw
 * its glyphs with CSS content, an SVG or text; what every theme owes is:
 *
 *   states   three clicks step System -> Light -> Dark -> System, each
 *            stamped on <html> as data-theme (System removes it)
 *   name     the button has an accessible name that includes the state
 *            #mode-state announces, and the three states read differently
 *   target   the button is at least 44x44 CSS px (WCAG 2.5.5)
 *   persists after a reload the page opens in the chosen mode
 *   applies  the painted canvas is the one that mode gives: Light and
 *            Dark the canvases a light and a dark OS give, System the
 *            OS's own, both after the click and after the reload
 */

const EXPECTED = ['light', 'dark', 'system'];

/* Wait out a theme's cross-fade and any view transition. A reload of a
   theme with `@view-transition { navigation: auto }` (sebastienrousseau)
   animates in under a ::view-transition overlay that takes the clicks, so
   a click in that moment measured the overlay, not the control. */
const settle = (page) => page.evaluate(async () => {
  getComputedStyle(document.body).backgroundColor;
  const moving = document.getAnimations().filter((a) => a instanceof CSSTransition
    || String(a.effect?.pseudoElement || '').startsWith('::view-transition'));
  await Promise.all(moving.map((a) => a.finished.catch(() => {})));
});

const canvasOf = (page) => page.evaluate(async () => {
  // The canvas is the body's background, or the root's where the body has none.
  const body = getComputedStyle(document.body).backgroundColor;
  return body === 'rgba(0, 0, 0, 0)' ? getComputedStyle(document.documentElement).backgroundColor : body;
});

const snapshot = async (page, button) => {
  const read = await page.evaluate(() => ({
    attr: document.documentElement.getAttribute('data-theme') || 'system',
    state: document.getElementById('mode-state')?.textContent.trim() || '',
  }));
  // The first line of the ARIA snapshot is `- button "<name>"`, YAML-quoted
  // as a whole when the name holds a colon.
  const aria = (await button.ariaSnapshot()).split('\n')[0].replace(/''/g, "'");
  const name = (aria.match(/button "((?:[^"\\]|\\.)*)"/) || [])[1] || '';
  const box = await button.boundingBox();
  await settle(page);
  return { ...read, name, box, canvas: await canvasOf(page) };
};

/* The canvas each mode must paint: `canvas` holds what a light and a dark
   OS give with no choice made, `os` is the preference of this page. */
const wantedCanvas = (mode, canvas, os) => canvas[mode === 'system' ? os : mode];

const checkStep = (site, i, mode, seen, canvas, os, fails) => {
  const at = `${site}: click ${i + 1} (${mode})`;
  if (seen.attr !== mode) fails.push(`${at} stamps data-theme=${seen.attr}`);
  if (!seen.state) fails.push(`${at} leaves the accessible mode state empty`);
  if (!seen.name) fails.push(`${at}: the control has no accessible name`);
  else if (seen.state && !seen.name.includes(seen.state)) {
    fails.push(`${at}: the control's name "${seen.name}" does not include its state "${seen.state}"`);
  }
  if (!seen.box || seen.box.width < 44 || seen.box.height < 44) {
    const size = seen.box ? `${Math.round(seen.box.width)}x${Math.round(seen.box.height)}` : 'not rendered';
    fails.push(`${at}: the control is ${size}, under the 44x44 target`);
  }
  const want = wantedCanvas(mode, canvas, os);
  if (seen.canvas !== want) fails.push(`${at} paints ${seen.canvas}, not the ${want} that mode gives`);
};

/* Click the control three times on a loaded page and report what is wrong.
   `canvas` is from readCanvases(); `os` is this page's colour scheme. */
export async function exerciseControl(page, site, canvas, os) {
  const fails = [];
  const button = page.locator('#mode-toggle');
  if (await button.count() !== 1 || await page.locator('#mode-state').count() !== 1) {
    return [`${site}: missing the #mode-toggle / #mode-state control contract`];
  }
  // Click only once the page's scripts have run: a click that lands before
  // the handler is bound measures the race, not the control (jspassgen-site
  // failed that way under load).
  await page.waitForLoadState('load');
  await settle(page);
  const states = new Set([(await snapshot(page, button)).state]);
  for (let i = 0; i < EXPECTED.length; i++) {
    const mode = EXPECTED[i];
    await button.click();
    const seen = await snapshot(page, button);
    states.add(seen.state);
    checkStep(site, i, mode, seen, canvas, os, fails);
    await page.reload({ waitUntil: 'load' });
    await settle(page);
    const after = await snapshot(page, button);
    if (after.attr !== mode) fails.push(`${site}: after reload, ${mode} came back as ${after.attr}`);
    const want = wantedCanvas(mode, canvas, os);
    if (after.canvas !== want) fails.push(`${site}: after reload, ${mode} paints ${after.canvas}, not ${want}`);
  }
  if (states.size < 3) fails.push(`${site}: the control announces ${states.size} distinct state(s), not 3`);
  return fails;
}

/* The page canvas an OS light and dark preference give, before any click. */
export async function readCanvases(browser, url) {
  const out = {};
  for (const scheme of ['light', 'dark']) {
    const ctx = await browser.newContext({ colorScheme: scheme });
    const page = await ctx.newPage();
    await page.goto(url, { waitUntil: 'domcontentloaded' });
    await settle(page);
    out[scheme] = await canvasOf(page);
    await ctx.close();
  }
  return out;
}
