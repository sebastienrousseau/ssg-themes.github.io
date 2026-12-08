/*!
 * Waveform runtime: the three-state colour mode control, the menu
 * disclosure, the current-page marker and the theme's own wave regions.
 * No dependencies; loaded with `defer`. SPDX-License-Identifier: MIT
 */
(function () {
  'use strict';

  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* Three states: "system" is the absence of `data-theme` and of the
     stored value, which is what theme-init.js expects. */
  function currentMode() {
    var set = root.getAttribute('data-theme');
    return set === 'light' || set === 'dark' ? set : 'system';
  }

  function storeMode(value) {
    try {
      if (value) localStorage.setItem('theme', value);
      else localStorage.removeItem('theme');
    } catch (e) {
      /* Storage unavailable: the choice applies for this page only. */
    }
  }

  function setupMode() {
    var mode = document.getElementById('mode-toggle');
    var state = document.getElementById('mode-state');
    if (!mode || !state) return;
    var order = ['system', 'light', 'dark'];
    var labels = {
      system: state.getAttribute('data-label-system') || 'System',
      light: mode.getAttribute('data-label-light') || 'Light',
      dark: mode.getAttribute('data-label-dark') || 'Dark'
    };
    state.textContent = labels[currentMode()];
    mode.addEventListener('click', function () {
      var next = order[(order.indexOf(currentMode()) + 1) % order.length];
      if (next === 'system') root.removeAttribute('data-theme');
      else root.setAttribute('data-theme', next);
      storeMode(next === 'system' ? null : next);
      state.textContent = labels[next];
    });
  }

  /* The menu button opens the navigation below the wide breakpoint. */
  function setupMenu() {
    var button = document.getElementById('menu-toggle');
    var header = document.querySelector('.site-header');
    if (!button || !header) return;
    function set(open) {
      header.classList.toggle('menu-open', open);
      button.setAttribute('aria-expanded', open ? 'true' : 'false');
    }
    button.addEventListener('click', function () {
      set(button.getAttribute('aria-expanded') !== 'true');
    });
    document.addEventListener('keydown', function (event) {
      if (event.key !== 'Escape' || button.getAttribute('aria-expanded') !== 'true') return;
      set(false);
      button.focus();
    });
  }

  function normalise(path) {
    return path.replace(/index\.html$/, '').replace(/\/+$/, '') || '/';
  }

  /* aria-current on the navigation link for this page. */
  function markCurrent() {
    var here = normalise(window.location.pathname);
    var links = document.querySelectorAll('.nav-link');
    for (var i = 0; i < links.length; i++) {
      var url = new URL(links[i].getAttribute('href'), window.location.href);
      if (url.origin === window.location.origin && normalise(url.pathname) === here) {
        links[i].setAttribute('aria-current', 'page');
      }
    }
  }

  setupMode();
  setupMenu();
  markCurrent();
})();
