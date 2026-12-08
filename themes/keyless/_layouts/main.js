/* SPDX-License-Identifier: MIT */
/*
 * The colour-mode control in the top bar, and the search slot.
 *
 * Three states, not two: System, Light and Dark. "System" is the absence
 * of data-theme on <html> and of the stored value, which is what
 * theme-init.js expects, so a visitor can always go back to following
 * the operating system. The button's accessible name is its label plus
 * the state in #mode-state, so it always says which mode is in force.
 */
(function () {
  'use strict';

  function ready(fn) {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', fn, { once: true });
    } else {
      fn();
    }
  }

  function store(value) {
    try {
      if (value) {
        localStorage.setItem('theme', value);
      } else {
        localStorage.removeItem('theme');
      }
    } catch (e) {
      /* Storage unavailable: the choice lasts for this page only. */
    }
  }

  ready(function () {
    var root = document.documentElement;

    /* Older generators append the search trigger to <body> instead of
       filling the slot; move it into the slot so the header holds it. */
    var slot = document.querySelector('[data-ssg-search]');
    var searchButton = document.getElementById('ssg-search-btn');
    if (slot && searchButton) {
      slot.replaceWith(searchButton);
    }

    var mode = document.getElementById('mode-toggle');
    var modeState = document.getElementById('mode-state');
    if (!mode || !modeState) {
      return;
    }

    var order = ['system', 'light', 'dark'];
    var labels = {
      system: modeState.getAttribute('data-label-system') || 'System',
      light: mode.getAttribute('data-label-light') || 'Light',
      dark: mode.getAttribute('data-label-dark') || 'Dark'
    };

    var current = function () {
      var set = root.getAttribute('data-theme');
      return set === 'light' || set === 'dark' ? set : 'system';
    };

    var apply = function (next) {
      if (next === 'system') {
        root.removeAttribute('data-theme');
        store(null);
      } else {
        root.setAttribute('data-theme', next);
        store(next);
      }
      modeState.textContent = labels[next];
    };

    modeState.textContent = labels[current()];

    mode.addEventListener('click', function () {
      apply(order[(order.indexOf(current()) + 1) % order.length]);
    });
  });
})();
