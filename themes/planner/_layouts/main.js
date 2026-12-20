/*!
 * Planner runtime: colour mode and search controls. No dependencies;
 * loaded with `defer`. SPDX-License-Identifier: MIT
 */
(function () {
  'use strict';

  var root = document.documentElement;

  /* Three states: "system" is the absence of `data-theme` and of the
     stored value, which is what theme-init.js expects. */
  function setupMode() {
    var mode = document.getElementById('mode-toggle');
    var modeState = document.getElementById('mode-state');
    if (!mode || !modeState) return;

    var order = ['system', 'light', 'dark'];
    var labels = {
      system: modeState.getAttribute('data-label-system') || 'System',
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

  function setupSearch() {
    var overlay = document.getElementById('ssg-search-overlay');
    var header = document.getElementById('ssg-search-header');
    var input = document.getElementById('ssg-search-input');
    var trigger = document.getElementById('ssg-search-btn');
    if (!overlay || !header || !input || !trigger) return;

    input.placeholder = 'Search reflections...';
    var close = document.createElement('button');
    close.id = 'planner-search-close';
    close.type = 'button';
    close.setAttribute('aria-label', 'Close search');
    close.textContent = '\u00d7';
    header.appendChild(close);

    close.addEventListener('keydown', function (event) {
      if (event.key === 'Enter') event.stopPropagation();
    });

    close.addEventListener('click', function () {
      overlay.click();
      trigger.focus();
    });

    input.addEventListener('input', function () {
      setTimeout(function () {
        var empty = overlay.querySelector('.ssg-no-results');
        if (empty) empty.textContent = 'No results for “' + input.value.trim() + '”.';
      }, 0);
    });

    overlay.addEventListener('click', function (event) {
      if (event.target === overlay) trigger.focus();
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && overlay.classList.contains('active')) {
        trigger.focus();
      }
    });
  }

  setupMode();
  setupSearch();
})();
