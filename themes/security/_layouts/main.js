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

  /* The generator injects its search widget with English strings. The
     header carries the page language's labels as data-search-* values;
     put them on the widget, and translate the result status lines the
     widget writes as the visitor types. */
  function setText(el, text) {
    if (el && text && el.textContent !== text) {
      el.textContent = text;
    }
  }

  function labelWidget(d) {
    var button = document.getElementById('ssg-search-btn');
    var overlay = document.getElementById('ssg-search-overlay');
    var input = document.getElementById('ssg-search-input');
    if (button) {
      button.setAttribute('aria-label', d.searchLabel);
      setText(button.querySelector('span'), d.searchLabel);
    }
    if (overlay) {
      overlay.setAttribute('aria-label', d.searchLabel);
    }
    if (input) {
      input.setAttribute('aria-label', d.searchLabel);
      input.setAttribute('placeholder', d.searchPlaceholder);
    }
    var hints = [d.searchClose, d.searchNavigate, d.searchOpen];
    var spans = document.querySelectorAll('.ssg-search-footer > span');
    for (var i = 0; i < spans.length && i < hints.length; i++) {
      var last = spans[i].lastChild;
      if (last && last.nodeType === 3 && hints[i]) {
        last.textContent = ' ' + hints[i];
      }
    }
  }

  function statusText(d, text) {
    if (text === 'No results found') {
      return d.searchNone;
    }
    var m = /^(\d+) results? found$/.exec(text);
    if (!m) {
      return null;
    }
    var n = Number(m[1]);
    var template = n === 1 ? d.searchCountOne : d.searchCount;
    return template.replace('{n}', n.toLocaleString(document.documentElement.lang));
  }

  function watchResults(d) {
    var status = document.getElementById('ssg-sr-status');
    var results = document.getElementById('ssg-search-results');
    var input = document.getElementById('ssg-search-input');
    if (!status || !results || !input || typeof MutationObserver !== 'function') {
      return;
    }
    new MutationObserver(function () {
      setText(status, statusText(d, status.textContent));
      var none = results.querySelector('.ssg-no-results:not([data-localised])');
      if (none) {
        none.setAttribute('data-localised', '');
        setText(none, d.searchNoneFor.replace('{q}', input.value.trim()));
      }
    }).observe(results.parentNode, { childList: true, subtree: true, characterData: true });
  }

  function localiseSearch() {
    var nav = document.querySelector('.site-nav');
    var d = nav ? nav.dataset : null;
    if (!d || !d.searchLabel) {
      return;
    }
    labelWidget(d);
    watchResults(d);
  }

  ready(function () {
    var root = document.documentElement;

    localiseSearch();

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
