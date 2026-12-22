/*!
 * Club runtime: the three-state colour mode control and the home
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
      label.textContent = paused
        ? (toggle.getAttribute('data-label-play') || 'Play the background video')
        : (toggle.getAttribute('data-label-pause') || 'Pause the background video');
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

    show(true);
    var started = false;
    var events = ['pointermove', 'pointerdown', 'touchstart', 'keydown', 'scroll'];
    function onInteract() {
      if (started || stillWanted()) return;
      started = true;
      events.forEach(function (ev) { window.removeEventListener(ev, onInteract); });
      if (toggle.getAttribute('aria-pressed') === 'true') start();
    }
    events.forEach(function (ev) { window.addEventListener(ev, onInteract, { once: true, passive: true }); });
  }

  setupMode();
  setupVideo();
})();

/* lang-switch:start
   The language selector every theme shares. Source:
   shared/lang-switch/lang-switch.js; `python3 scripts/lang_switch.py sync`
   copies it here. The menu is a <details> that works without script; this
   adds what a disclosure lacks: Escape closes it and returns focus to the
   toggle, and a click or tap outside closes it. Each entry also takes the
   page's own same-origin hreflang alternate, so a theme built without the
   i18n plugin (which rewrites data-lang entries) still links to this page's
   translation rather than the locale home. When the menu opens it is
   nudged sideways, if need be, to stay inside the viewport: where the
   toggle sits in a header row varies by theme and by width. */
(function langSwitch() {
  "use strict";
  var boxes = Array.prototype.slice.call(document.querySelectorAll("details.ap-lang"));
  if (!boxes.length) return;
  var alternates = {};
  document.querySelectorAll('link[rel="alternate"][hreflang]').forEach(function (link) {
    var code = (link.getAttribute("hreflang") || "").slice(0, 2).toLowerCase();
    if (!code || code === "x-" || alternates[code]) return;
    try {
      var url = new URL(link.getAttribute("href"), window.location.href);
      if (url.origin === window.location.origin) alternates[code] = url.pathname + url.search + url.hash;
    } catch (err) { /* keep the entry's own link */ }
  });
  boxes.forEach(function (box) {
    box.querySelectorAll(".ap-lang-item[data-lang]").forEach(function (item) {
      var target = alternates[item.getAttribute("data-lang")];
      if (target) item.setAttribute("href", target);
    });
  });
  function keepInView(box) {
    var menu = box.querySelector(".ap-lang-menu");
    if (!menu) return;
    menu.style.removeProperty("translate");
    if (!box.open) return;
    var rect = menu.getBoundingClientRect();
    var edge = 8;
    var shift = 0;
    if (rect.left < edge) shift = edge - rect.left;
    else if (rect.right > window.innerWidth - edge) shift = window.innerWidth - edge - rect.right;
    if (shift) menu.style.setProperty("translate", Math.round(shift) + "px 0");
  }
  boxes.forEach(function (box) {
    box.addEventListener("toggle", function () { keepInView(box); });
  });
  window.addEventListener("resize", function () { boxes.forEach(keepInView); });
  document.addEventListener("click", function (event) {
    boxes.forEach(function (box) {
      if (box.open && !box.contains(event.target)) box.open = false;
    });
  });
  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") return;
    boxes.forEach(function (box) {
      if (!box.open) return;
      var inside = box.contains(document.activeElement);
      box.open = false;
      if (inside) {
        var toggle = box.querySelector("summary");
        if (toggle) toggle.focus();
      }
    });
  });
})();
/* lang-switch:end */
