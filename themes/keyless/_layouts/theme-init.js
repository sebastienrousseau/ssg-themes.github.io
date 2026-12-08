/* SPDX-License-Identifier: MIT */
/*
 * Runs before first paint so a stored theme is applied without a flash
 * of the wrong palette. Only an explicit choice is stamped onto <html>;
 * with none stored, the stylesheet's prefers-color-scheme block decides.
 */
(function () {
  var root = document.documentElement;
  root.classList.remove('no-js');
  try {
    var saved = localStorage.getItem('theme');
    if (saved === 'dark' || saved === 'light') {
      root.setAttribute('data-theme', saved);
    }
  } catch (e) {
    /* Private browsing or blocked storage: follow the OS preference. */
  }
})();
