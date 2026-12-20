/*!
 * Runs before first paint (loaded synchronously in <head>) so a stored
 * colour-scheme choice applies without a flash of the wrong palette.
 *
 * Only an explicit choice is stamped onto <html>. With none stored the
 * attribute stays off and the stylesheet's prefers-color-scheme block
 * decides, so the page follows the operating system.
 */
(function () {
  var root = document.documentElement;
  root.classList.remove('no-js');
  root.classList.add('has-js');
  try {
    var saved = localStorage.getItem('theme');
    if (saved === 'dark' || saved === 'light') {
      root.setAttribute('data-theme', saved);
    }
  } catch (e) {
    /* Private browsing or blocked storage: follow the OS preference. */
  }
})();
