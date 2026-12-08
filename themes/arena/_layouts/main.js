/*! SPDX-License-Identifier: MIT
 * Arena behaviour: the navigation disclosure, the search trigger docked in
 * the header, and the three-state colour-mode control. Every control is in
 * the markup and usable before this runs; this only upgrades them.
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

  function initNav() {
    var toggle = document.getElementById('navToggle');
    var menu = document.getElementById('navMenu');
    if (!toggle || !menu) return;

    var setNav = function (open) {
      toggle.setAttribute('aria-expanded', String(open));
      menu.setAttribute('data-open', String(open));
    };
    setNav(false);

    toggle.addEventListener('click', function () {
      setNav(toggle.getAttribute('aria-expanded') !== 'true');
    });

    /* Escape closes the menu and hands focus back to its button. */
    menu.addEventListener('keydown', function (event) {
      if (event.key === 'Escape') {
        setNav(false);
        toggle.focus();
      }
    });

    document.addEventListener('click', function (event) {
      if (toggle.getAttribute('aria-expanded') === 'true' &&
          !menu.contains(event.target) && !toggle.contains(event.target)) {
        setNav(false);
      }
    });

    var wide = window.matchMedia('(min-width: 62.0625rem)');
    if (typeof wide.addEventListener === 'function') {
      wide.addEventListener('change', function (mq) {
        if (mq.matches) setNav(false);
      });
    }
  }

  /* The generator appends its search trigger at the end of the body; moving
     it into the header slot puts it in the tab order where it is painted.
     The badge names the real shortcut (Cmd K on Apple, Ctrl K elsewhere),
     and the accessible name says what a sighted visitor reads. */
  function initSearch() {
    var trigger = document.getElementById('ssg-search-btn');
    var slot = document.querySelector('[data-ssg-search]');
    if (trigger && slot) slot.replaceWith(trigger);

    var hint = document.querySelector('#ssg-search-btn kbd');
    if (!hint) return;
    var platform = (navigator.userAgentData && navigator.userAgentData.platform) ||
      navigator.platform || '';
    hint.textContent = /mac|iphone|ipad|ipod/i.test(platform) ? '⌘K' : 'Ctrl K';
    if (trigger) trigger.setAttribute('aria-label', 'Search ' + hint.textContent);
  }

  /* System, Light, Dark, in that order. System removes the attribute so
     prefers-color-scheme decides; the other two are stored and stamped on
     <html>. #mode-state sits inside the button, so its name carries it. */
  function initMode() {
    var root = document.documentElement;
    var mode = document.getElementById('mode-toggle');
    var state = document.getElementById('mode-state');
    if (!mode || !state) return;

    var order = ['system', 'light', 'dark'];
    var labels = {
      system: state.getAttribute('data-label-system') || 'System',
      light: mode.getAttribute('data-label-light') || 'Light',
      dark: mode.getAttribute('data-label-dark') || 'Dark'
    };
    var current = function () {
      var value = root.getAttribute('data-theme');
      return value === 'light' || value === 'dark' ? value : 'system';
    };
    var apply = function (value) {
      try {
        if (value === 'system') localStorage.removeItem('theme');
        else localStorage.setItem('theme', value);
      } catch (e) { /* storage unavailable */ }
      if (value === 'system') root.removeAttribute('data-theme');
      else root.setAttribute('data-theme', value);
      state.textContent = labels[value];
    };

    state.textContent = labels[current()];
    mode.addEventListener('click', function () {
      apply(order[(order.indexOf(current()) + 1) % order.length]);
    });
  }

  /* A wide table scrolls inside its own box, so it must be reachable and
     named for keyboard users (WCAG 2.1.1). */
  function initTables() {
    document.querySelectorAll('.prose table').forEach(function (table) {
      var wrap = table.parentElement;
      /* A build step may already have wrapped it; reuse that box. */
      if (!wrap || !wrap.classList.contains('table-responsive')) {
        wrap = document.createElement('div');
        wrap.className = 'table-responsive';
        table.replaceWith(wrap);
        wrap.appendChild(table);
      }
      wrap.setAttribute('tabindex', '0');
      wrap.setAttribute('role', 'region');
      wrap.setAttribute('aria-label', 'Table, scrollable');
    });
  }

  ready(function () {
    initNav();
    initSearch();
    initMode();
    initTables();
  });
})();
