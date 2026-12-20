(function () {
  'use strict';
  var root = document.documentElement;

  /* Older SSG releases emit the search trigger at a fixed viewport position
     instead of replacing the declared header slot. Normalise both. */
  function adoptSearch() {
    var slot = document.querySelector('[data-ssg-search]');
    var button = document.getElementById('ssg-search-btn');
    if (!slot || !button) return false;
    slot.replaceWith(button);
    return true;
  }
  if (!adoptSearch() && typeof MutationObserver === 'function') {
    var observer = new MutationObserver(function () {
      if (adoptSearch()) observer.disconnect();
    });
    observer.observe(document.body, { childList: true, subtree: true });
  }

  /* Mobile menu: a disclosure button that closes on Escape, on a link and
     on a click outside. */
  var toggle = document.getElementById('navToggle');
  var menu = document.getElementById('navMenu');
  function setMenu(open) {
    toggle.setAttribute('aria-expanded', String(open));
    menu.classList.toggle('is-open', open);
  }
  if (toggle && menu) {
    toggle.addEventListener('click', function () {
      setMenu(toggle.getAttribute('aria-expanded') !== 'true');
    });
    menu.addEventListener('click', function (event) {
      if (event.target.closest('a')) setMenu(false);
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        setMenu(false);
        toggle.focus();
      }
    });
    document.addEventListener('click', function (event) {
      if (!menu.contains(event.target) && !toggle.contains(event.target)) setMenu(false);
    });
  }

  /* Three states: "system" is the absence of data-theme, so a visitor can
     hand the choice back to the operating system. */
  var mode = document.getElementById('mode-toggle');
  var state = document.getElementById('mode-state');
  if (mode && state) {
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
      if (value === 'system') {
        root.removeAttribute('data-theme');
        try { localStorage.removeItem('theme'); } catch (error) { /* storage blocked */ }
      } else {
        root.setAttribute('data-theme', value);
        try { localStorage.setItem('theme', value); } catch (error) { /* storage blocked */ }
      }
      state.textContent = labels[value];
    };
    state.textContent = labels[current()];
    mode.addEventListener('click', function () {
      apply(order[(order.indexOf(current()) + 1) % order.length]);
    });
  }

  /* Copy buttons for the package-manager commands. Built here rather than
     written in the page, so a reader without JavaScript never meets a dead
     control. Labels come from data attributes, so each language keeps its
     own wording. */
  if (navigator.clipboard) {
    document.querySelectorAll('[data-copy-label]').forEach(function (cmd) {
      var code = cmd.querySelector('code');
      if (!code) return;
      var label = cmd.getAttribute('data-copy-label');
      var done = cmd.getAttribute('data-copied-label') || label;
      var button = document.createElement('button');
      button.type = 'button';
      button.className = 'copy-btn';
      button.textContent = label;
      button.setAttribute('aria-label', label + ': ' + code.textContent.trim());
      button.addEventListener('click', function () {
        navigator.clipboard.writeText(code.textContent.trim()).then(function () {
          button.textContent = done;
          setTimeout(function () { button.textContent = label; }, 2000);
        }, function () { /* permission refused: the command stays selectable */ });
      });
      cmd.appendChild(button);
    });
  }
})();
