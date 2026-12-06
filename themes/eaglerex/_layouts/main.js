/*!
 * eaglerex.com runtime: the three-state colour mode control and the home
 * page background video. No dependencies; loaded with `defer`.
 */
(function () {
  'use strict';

  var root = document.documentElement;

  /* ---------------- theme mode (system / light / dark) ---------------- */
  /* Three states: "system" is the absence of `data-theme` and of the
     stored value, which is what theme-init.js expects. */
  function setupMode() {
    var mode = document.getElementById('mode-toggle');
    var modeState = document.getElementById('mode-state');
    if (!mode || !modeState) return;

    var order = ['system', 'light', 'dark'];
    var labels = {
      system: modeState.textContent.trim(),
      light: mode.getAttribute('data-label-light') || 'Light',
      dark: mode.getAttribute('data-label-dark') || 'Dark'
    };

    function current() {
      var set = root.getAttribute('data-theme');
      return set === 'light' || set === 'dark' ? set : 'system';
    }

    function store(value) {
      try {
        if (value) localStorage.setItem('theme', value);
        else localStorage.removeItem('theme');
      } catch (e) {
        /* Storage unavailable: the choice applies for this page only. */
      }
    }

    function apply(next) {
      if (next === 'system') {
        root.removeAttribute('data-theme');
        store(null);
      } else {
        root.setAttribute('data-theme', next);
        store(next);
      }
      modeState.textContent = labels[next];
    }

    modeState.textContent = labels[current()];
    mode.addEventListener('click', function () {
      apply(order[(order.indexOf(current()) + 1) % order.length]);
    });
  }

  /* ---------------- background video ---------------- */
  /* The poster is the first view. The video source is set only after
     the load event, and never for reduced motion or Save-Data, so it
     cannot delay the page. Once it plays, the pause button appears:
     motion that lasts more than five seconds must be stoppable
     (WCAG 2.2.2). */
  function stillWanted() {
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var saveData = navigator.connection && navigator.connection.saveData;
    return reduce || saveData;
  }

  function setupVideo() {
    var video = document.querySelector('.hero-video');
    var toggle = document.getElementById('video-toggle');
    if (!video || !toggle || stillWanted()) return;
    var label = toggle.querySelector('.visually-hidden');

    function show(paused) {
      toggle.hidden = false;
      toggle.setAttribute('aria-pressed', paused ? 'true' : 'false');
      label.textContent = paused ? 'Play the background video' : 'Pause the background video';
    }

    toggle.addEventListener('click', function () {
      if (video.paused) {
        video.play().then(function () { show(false); }, function () {});
      } else {
        video.pause();
        show(true);
      }
    });

    function start() {
      video.muted = true;
      video.src = video.getAttribute('data-src');
      video.play().then(function () { show(false); }, function () {});
    }

    if (document.readyState === 'complete') start();
    else window.addEventListener('load', start, { once: true });
  }

  setupMode();
  setupVideo();
})();
