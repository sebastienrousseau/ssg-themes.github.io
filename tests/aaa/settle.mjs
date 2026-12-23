// SPDX-License-Identifier: Apache-2.0 OR MIT
// A gallery picture must show the theme as a visitor first sees it: at the
// top, in light mode, fully painted. `load` alone was not that: lazy and
// CloudCDN images still decoding, reveal transitions mid-flight and a
// smooth-scroll restore left half-painted heroes in several captures.
export async function settle(page) {
  await page.waitForLoadState('networkidle', { timeout: 15000 }).catch(() => {});
  await page.evaluate(async () => {
    scrollTo({ top: 0, behavior: 'instant' });
    await document.fonts.ready;
    const inView = [...document.images].filter((img) => {
      const r = img.getBoundingClientRect();
      return r.bottom > 0 && r.top < innerHeight && r.width > 0;
    });
    await Promise.all(inView.map((img) => (img.complete ? img.decode().catch(() => {})
      : new Promise((done) => { img.addEventListener('load', done, { once: true }); img.addEventListener('error', done, { once: true }); }))));
    const frame = () => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
    await frame();
    // Finite, time-based animations only, and never more than 3 s: a
    // scroll-driven animation (academic's) never finishes at the top of the
    // page, and an infinite one never finishes at all.
    const finite = document.getAnimations().filter((a) => a.timeline === document.timeline
      && a.effect && Number.isFinite(a.effect.getComputedTiming().endTime));
    await Promise.race([
      Promise.all(finite.map((a) => a.finished.catch(() => {}))),
      new Promise((done) => setTimeout(done, 3000)),
    ]);
    scrollTo({ top: 0, behavior: 'instant' });
    await frame();
  });
}
