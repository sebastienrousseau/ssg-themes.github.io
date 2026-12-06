// SPDX-License-Identifier: Apache-2.0 OR MIT
/* A time limit for a browser step that has none of its own.
 *
 * Playwright's page.evaluate and keyboard.press never time out. The focus
 * walk follows every Tab with a frame wait and a probe, so a renderer that
 * stops painting or stops answering leaves the gate pending for ever with
 * node and Chromium idle: a full gallery run sat on one for 25 minutes,
 * and a later one was abandoned for a 68-page subset. With a limit the
 * step fails and names its page, viewport and tab; run.sh then retries
 * the batch once in a fresh browser, as it does for any batch that exits
 * without an assertion. */
export const STALL_MS = Number(process.env.AAA_STALL_MS || 20000);

export function within(promise, what, ms = STALL_MS) {
  let timer;
  const stall = new Promise((_, reject) => {
    timer = setTimeout(() => reject(new Error(`stalled ${ms / 1000}s: ${what}`)), ms);
  });
  return Promise.race([promise, stall]).finally(() => clearTimeout(timer));
}
