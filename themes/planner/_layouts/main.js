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

  /* Visitor-facing strings come from data-label-* attributes on <body>,
     rendered from each page's front matter, so French pages read French.
     The English fallbacks match the English front matter. */
  var body = document.body;
  function label(name, fallback) {
    return (body && body.getAttribute('data-label-' + name)) || fallback;
  }

  /* The generator injects its search widget in English; restate its
     visible text and accessible names in the page's language. */
  function localiseSearchChrome(overlay, input, trigger) {
    var search = label('search', 'Search');
    input.placeholder = label('search-placeholder', 'Search reflections...');
    input.setAttribute('aria-label', search);
    overlay.setAttribute('aria-label', search);
    trigger.setAttribute('aria-label', search);
    var text = trigger.querySelector('span');
    if (text) text.textContent = search;
    var keys = ['key-close', 'key-nav', 'key-open'];
    var hints = overlay.querySelectorAll('.ssg-search-footer > span');
    for (var i = 0; i < hints.length && i < keys.length; i++) {
      var last = hints[i].lastChild;
      if (last && last.nodeType === 3) last.nodeValue = ' ' + label(keys[i], last.nodeValue.trim());
    }
    var kbds = { Esc: 'kbd-esc', Enter: 'kbd-enter' };
    var keyNames = overlay.querySelectorAll('.ssg-search-footer kbd');
    for (var k = 0; k < keyNames.length; k++) {
      var name = kbds[keyNames[k].textContent];
      if (name) keyNames[k].textContent = label(name, keyNames[k].textContent);
    }
  }

  /* The generator's live region announces "N results found" in English. */
  function localiseStatus(status) {
    function rewrite() {
      var said = status.textContent.trim();
      var match = /^(\d+) results? found$/.exec(said);
      var next = null;
      if (said === 'No results found') next = label('found-none', said);
      else if (match && match[1] === '1') next = label('found-one', said);
      else if (match) next = label('found-many', said).replace('%d', match[1]);
      if (next !== null && next !== said) status.textContent = next;
    }
    new MutationObserver(rewrite).observe(status, { childList: true, characterData: true, subtree: true });
  }

  function addClose(overlay, header, trigger) {
    var close = document.createElement('button');
    close.id = 'planner-search-close';
    close.type = 'button';
    close.setAttribute('aria-label', label('search-close', 'Close search'));
    close.textContent = '\u00d7';
    header.appendChild(close);

    close.addEventListener('keydown', function (event) {
      if (event.key === 'Enter') event.stopPropagation();
    });

    close.addEventListener('click', function () {
      overlay.click();
      trigger.focus();
    });
  }

  function setupSearch() {
    var overlay = document.getElementById('ssg-search-overlay');
    var header = document.getElementById('ssg-search-header');
    var input = document.getElementById('ssg-search-input');
    var trigger = document.getElementById('ssg-search-btn');
    if (!overlay || !header || !input || !trigger) return;

    localiseSearchChrome(overlay, input, trigger);
    addClose(overlay, header, trigger);
    var status = document.getElementById('ssg-sr-status');
    if (status && window.MutationObserver) localiseStatus(status);

    input.addEventListener('input', function () {
      setTimeout(function () {
        var empty = overlay.querySelector('.ssg-no-results');
        if (empty) {
          empty.textContent = label('search-none', 'No results for \u201c%s\u201d.').replace('%s', input.value.trim());
        }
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
