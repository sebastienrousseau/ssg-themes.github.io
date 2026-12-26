/*!
 * Runs before first paint (loaded synchronously in <head>) so the stored
 * theme is applied without a flash of the wrong palette.
 *
 * Only an explicit user choice is stamped onto <html>. When no choice has
 * been stored the attribute is deliberately left off, so the stylesheet's
 * `prefers-color-scheme` block decides and the page follows the OS.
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
    /* Private browsing or blocked storage: fall back to the OS preference. */
  }
})();

/*!
 * A browser fetches a lazy picture long before it is near the screen: 21 of
 * them on the gallery home. The class keeps each one out of the layout, so it
 * is not fetched, until its frame is a quarter of a screen away. The frame
 * keeps the space. Without this script every picture shows as usual.
 */
(function () {
  if (!('IntersectionObserver' in window)) return;
  document.documentElement.classList.add('pictures-wait');
  document.addEventListener('DOMContentLoaded', function () {
    var watcher = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-near');
        watcher.unobserve(entry.target);
      });
    }, { rootMargin: '25% 0px' });
    document.querySelectorAll('.card-shot, .tp-phone').forEach(function (frame) {
      watcher.observe(frame);
    });
  });
})();
