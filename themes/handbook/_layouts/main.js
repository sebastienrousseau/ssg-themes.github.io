/*!
 * SPDX-License-Identifier: MIT
 * Handbook behaviour: the three-state colour mode control, and the
 * search button moved into its header slot.
 *
 * Every control is present in the markup before this runs; without
 * JavaScript the mode control is hidden and the page follows the OS.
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

  /* Some generator versions append the search trigger to <body> instead
     of filling the slot; move it so the header geometry is the same. */
  function placeSearch() {
    var slot = document.querySelector('[data-ssg-search]');
    var button = document.getElementById('ssg-search-btn');
    if (slot && button) {
      slot.replaceWith(button);
    }
  }

  function store(next) {
    try {
      if (next === 'system') {
        localStorage.removeItem('theme');
      } else {
        localStorage.setItem('theme', next);
      }
    } catch (e) {
      /* Storage unavailable: the choice applies for this page only. */
    }
  }

  /* System, Light, Dark. "System" is the absence of data-theme and of the
     stored value, which is what theme-init.js reads. */
  function modeControl() {
    var root = document.documentElement;
    var mode = document.getElementById('mode-toggle');
    var state = document.getElementById('mode-state');
    if (!mode || !state) {
      return;
    }
    var order = ['system', 'light', 'dark'];
    var labels = {
      system: state.getAttribute('data-label-system') || state.textContent.trim(),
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
      } else {
        root.setAttribute('data-theme', next);
      }
      store(next);
      state.textContent = labels[next];
    };
    state.textContent = labels[current()];
    mode.addEventListener('click', function () {
      apply(order[(order.indexOf(current()) + 1) % order.length]);
    });
  }

  ready(function () {
    placeSearch();
    modeControl();
  });
})();
