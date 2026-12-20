/*!
 * Cycling runtime: the three-state colour mode control and the home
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
  /* The poster is the first view. With preload="none" the video is
     fetched only when played: after the load event, and never for
     reduced motion or Save-Data, so it cannot delay the page. Once it plays, the pause button appears:
     motion that lasts more than five seconds must be stoppable
     (WCAG 2.2.2). */
  var motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');

  function stillWanted() {
    var reduceData = window.matchMedia('(prefers-reduced-data: reduce)').matches;
    var saveData = navigator.connection && navigator.connection.saveData;
    return motionQuery.matches || reduceData || saveData;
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
      video.play().then(function () { show(false); }, function () {});
    }

    /* Reduced motion switched on mid-visit: stop, and leave the choice
       to play again with the visitor. */
    if (motionQuery.addEventListener) {
      motionQuery.addEventListener('change', function () {
        if (motionQuery.matches && !video.paused) {
          video.pause();
          show(true);
        }
      });
    }

    /* Off screen, the loop only spends battery: pause it there and
       resume on return, unless the visitor paused it. */
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        var userPaused = toggle.getAttribute('aria-pressed') === 'true';
        if (entries[0].isIntersecting) {
          if (!userPaused && !toggle.hidden && video.paused) video.play().catch(function () {});
        } else if (!video.paused) {
          video.pause();
        }
      }).observe(video);
    }

    if (document.readyState === 'complete') start();
    else window.addEventListener('load', start, { once: true });
  }

  setupMode();
  setupVideo();
})();
