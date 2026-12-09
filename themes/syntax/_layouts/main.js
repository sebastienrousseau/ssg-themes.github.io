/*!
 * Syntax behaviour: a navigation disclosure, the search trigger docked in
 * the header, and the three-state colour-mode control.
 *
 * Both controls are present and usable in the markup before this file
 * runs; this only upgrades them.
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

  ready(function () {
    var root = document.documentElement;

    /* ---------------- navigation disclosure ---------------- */
    var navToggle = document.getElementById('navToggle');
    var navMenu = document.getElementById('navMenu');

    if (navToggle && navMenu) {
      var setNav = function (open) {
        navToggle.setAttribute('aria-expanded', String(open));
        navMenu.setAttribute('data-open', String(open));
      };

      setNav(false);

      navToggle.addEventListener('click', function () {
        setNav(navToggle.getAttribute('aria-expanded') !== 'true');
      });

      /* Escape closes the menu and returns focus to the control that
         opened it, so keyboard users are never stranded inside it. */
      navMenu.addEventListener('keydown', function (event) {
        if (event.key === 'Escape') {
          setNav(false);
          navToggle.focus();
        }
      });

      document.addEventListener('click', function (event) {
        if (
          navToggle.getAttribute('aria-expanded') === 'true' &&
          !navMenu.contains(event.target) &&
          !navToggle.contains(event.target)
        ) {
          setNav(false);
        }
      });

      /* Re-opening the desktop layout must not leave the menu in the
         collapsed state the small-screen rules depend on. */
      var wide = window.matchMedia('(min-width: 48rem)');
      var syncWidth = function (mq) {
        if (mq.matches) {
          setNav(false);
        }
      };
      if (typeof wide.addEventListener === 'function') {
        wide.addEventListener('change', syncWidth);
      }
    }

    /* ---------------- search trigger, into the header ---------------- */

    /* The generator appends its search trigger near the end of the body and
       fixes it to the viewport, so it renders at the top right of the header
       while sitting last in the document. Visually it is the fifth thing on the
       page; by keyboard it was tab stop 374 of 400, which means reaching the
       search on a 2,861-page site required tabbing through an entire page
       first. WCAG 2.4.3 asks focus order to preserve meaning and operability,
       and no automated checker can see this one — focus order is not decidable
       from markup alone, so axe passes it.

       Moving the node keeps its listeners, and the generator's script binds by
       id afterwards, so it finds the trigger wherever it now lives. Nothing
       moves on screen either: the trigger is out of flow in both places. */
    var searchTrigger = document.getElementById('ssg-search-btn');
    var searchSlot = document.querySelector('[data-ssg-search]');

    if (searchTrigger && searchSlot) {
      searchSlot.replaceWith(searchTrigger);
    }

    /* ---------------- search shortcut hint ---------------- */

    /* The generator ships the trigger labelled `<kbd>K</kbd>`, and its own
       handler opens the overlay on Cmd+K or Ctrl+K. Pressing K on its own does
       nothing, so the badge names a shortcut that does not exist — and the badge
       is the only place the shortcut is advertised.

       Corrected here rather than in the markup because there is no one right
       static answer: Cmd on a Mac, Ctrl everywhere else. It also cannot be got
       wrong in a way that matters, because a visitor without scripting has no
       search overlay for the shortcut to open.

       The trigger sits in the header row (moved there above), so the badge
       growing would push the nav sideways after first paint. styles.css sizes
       the badge for the longest label up front, so this only swaps glyphs. */
    var shortcutHint = document.querySelector('#ssg-search-btn kbd');

    if (shortcutHint) {
      var platform = (navigator.userAgentData && navigator.userAgentData.platform) ||
        navigator.platform || '';
      var apple = /mac|iphone|ipad|ipod/i.test(platform);
      shortcutHint.textContent = apple ? '\u2318K' : 'Ctrl K';

      /* The generator labels the trigger `aria-label="Search"` while its visible
         text reads "Search" plus the badge. WCAG 2.5.3 (Label in Name) wants the
         visible text inside the accessible name, and axe-core 4.14 checks it
         (label-content-name-mismatch), so the label is widened to say exactly
         what a sighted visitor reads. */
      if (searchTrigger) {
        searchTrigger.setAttribute('aria-label', 'Search ' + shortcutHint.textContent);
      }
    }

    /* ---------------- colour mode ---------------- */

    /* System, Light, Dark, in that order. System removes the attribute so
       the stylesheet's prefers-color-scheme block decides; the other two
       are stored and stamped on <html> (theme-init.js re-applies them
       before the next first paint). The state is announced by #mode-state,
       which sits inside the button, so its accessible name carries it. */
    var mode = document.getElementById('mode-toggle');
    var modeState = document.getElementById('mode-state');

    if (mode && modeState) {
      var order = ['system', 'light', 'dark'];
      var labels = {
        system: modeState.getAttribute('data-label-system') || 'System',
        light: mode.getAttribute('data-label-light') || 'Light',
        dark: mode.getAttribute('data-label-dark') || 'Dark'
      };
      var currentMode = function () {
        var value = root.getAttribute('data-theme');
        return value === 'light' || value === 'dark' ? value : 'system';
      };
      var applyMode = function (value) {
        if (value === 'system') {
          root.removeAttribute('data-theme');
          try { localStorage.removeItem('theme'); } catch (e) { /* storage unavailable */ }
        } else {
          root.setAttribute('data-theme', value);
          try { localStorage.setItem('theme', value); } catch (e) { /* storage unavailable */ }
        }
        modeState.textContent = labels[value];
      };

      modeState.textContent = labels[currentMode()];
      mode.addEventListener('click', function () {
        applyMode(order[(order.indexOf(currentMode()) + 1) % order.length]);
      });
    }

    /* A highlighted code block scrolls inside its own box rather than
       widening the page, so it is a scroll region and WCAG 2.1.1 needs it
       reachable by keyboard. A build step may already have marked it; shell
       blocks are left to terminal.js, which replaces them. */
    document.querySelectorAll('pre.highlight:not([tabindex])').forEach(function (block) {
      if (/\blanguage-(bash|console)\b/.test(block.className)) return;
      block.setAttribute('tabindex', '0');
      block.setAttribute('role', 'region');
      block.setAttribute('aria-label', 'Code block, scrollable');
    });
  });
})();
