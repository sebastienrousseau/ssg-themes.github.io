/**
 * SPDX-License-Identifier: MIT
 * Specification theme: colour mode, navigation drawer, search slot and
 * scrollable table regions. No brand strings; nothing here fetches off-origin.
 */

'use strict';

(function () {
  var root = document.documentElement;
  var searchIndex = null;

  /* 1. Visage 3-State Theme Engine */
  function applyTheme(mode) {
    root.setAttribute('data-theme-mode', mode);
    if (mode === 'system') {
      root.removeAttribute('data-theme');
      try { localStorage.removeItem('theme'); } catch (e) {}
    } else {
      root.setAttribute('data-theme', mode);
      try { localStorage.setItem('theme', mode); } catch (e) {}
    }

    announceMode(mode);
  }

  /* The control's accessible name is its visible-hidden text, so the
     state span carries the current mode: "Colour theme: Dark". */
  function announceMode(mode) {
    var state = document.getElementById('mode-state');
    if (!state) return;
    var label = state.getAttribute('data-label-' + mode);
    var toggle = document.getElementById('mode-toggle');
    if (!label && toggle) label = toggle.getAttribute('data-label-' + mode);
    state.textContent = label || mode.charAt(0).toUpperCase() + mode.slice(1);
  }

  function initThemeToggle() {
    var modeToggle = document.getElementById('mode-toggle');
    if (!modeToggle) return;
    var order = ['system', 'light', 'dark'];
    function currentMode() {
      var val = root.getAttribute('data-theme');
      return val === 'light' || val === 'dark' ? val : 'system';
    }
    root.setAttribute('data-theme-mode', currentMode());
    announceMode(currentMode());
    modeToggle.addEventListener('click', function () {
      var next = order[(order.indexOf(currentMode()) + 1) % order.length];
      applyTheme(next);
    });
  }

  /* 2. Responsive Navigation Drawer */
  function initNavigationDrawer() {
    var navToggle = document.getElementById('navToggle') || document.getElementById('navbarToggle');
    var navMenu = document.getElementById('navMenu') || document.getElementById('navbarMenu');
    function navbarToggle(open) {
      if (!navToggle || !navMenu) return;
      navToggle.setAttribute('aria-expanded', String(open));
      navMenu.setAttribute('data-open', String(open));
    }

    if (!navToggle || !navMenu) return;
    navbarToggle(false);
    navToggle.addEventListener('click', function () {
      var isOpen = navToggle.getAttribute('aria-expanded') === 'true';
      navbarToggle(!isOpen);
    });
    navMenu.addEventListener('click', function (e) {
      if (e.target.closest('a')) navbarToggle(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && navToggle.getAttribute('aria-expanded') === 'true') {
        navbarToggle(false);
        navToggle.focus();
      }
    });
    document.addEventListener('click', function (e) {
      if (!navMenu.contains(e.target) && !navToggle.contains(e.target)) {
        navbarToggle(false);
      }
    });
  }

  /* 3. Search Slot & Modal Controller */
  function placeSearch() {
    var nav = document.getElementById('navMenu');
    var slot = nav ? nav.querySelector('[data-ssg-search]') : null;
    var btn = document.getElementById('ssg-search-btn');
    if (slot && btn && btn !== slot) {
      slot.replaceWith(btn);
    } else if (nav && btn && btn.parentElement !== nav) {
      nav.appendChild(btn);
    }
  }

  function loadSearchIndex() {
    if (searchIndex || typeof fetch !== 'function') return;
    var manifest = document.querySelector('link[rel="manifest"]');
    var base = manifest ? manifest.getAttribute('href').replace(/manifest\.json$/, '') : '/';
    fetch(base + 'search-index.json')
      .then(function (res) { return res.ok ? res.json() : []; })
      .then(function (data) { searchIndex = data; })
      .catch(function () { searchIndex = []; });
  }

  function searchModal(open) {
    var modal = document.getElementById('ssg-search-overlay') || document.getElementById('searchModal');
    if (open) loadSearchIndex();
    if (modal) {
      modal.classList.toggle('active', open);
    }
  }
  window.searchModal = searchModal;

  /* 4. Wide tables scroll inside their own region; make that region
     reachable and named for keyboard and screen-reader users. */
  function initScrollRegions() {
    document.querySelectorAll('.table-responsive').forEach(function (el) {
      if (!el.hasAttribute('tabindex')) el.setAttribute('tabindex', '0');
      if (!el.hasAttribute('role')) el.setAttribute('role', 'region');
      if (!el.hasAttribute('aria-label')) {
        var caption = el.querySelector('caption');
        el.setAttribute('aria-label', caption ? caption.textContent.trim() : (document.body.getAttribute('data-label-table') || 'Table'));
      }
    });
  }

  /* 5. The generator's search dialog ships English chrome. Its labels and
     status messages are relabelled from the page's front matter (the
     data-label-search* attributes on <body>), so a French page reads French.
     Only the generator's own English strings are rewritten. */
  function labels() {
    return document.body ? document.body.dataset : {};
  }

  function relabelControl(id, text) {
    var el = document.getElementById(id);
    if (!el || !text) return el;
    el.setAttribute('aria-label', text);
    return el;
  }

  function relabelSearchChrome(d) {
    var btn = relabelControl('ssg-search-btn', d.labelSearch);
    var span = btn ? btn.querySelector('span') : null;
    if (span) span.textContent = d.labelSearch;
    relabelControl('ssg-search-overlay', d.labelSearch);
    var input = relabelControl('ssg-search-input', d.labelSearch);
    if (input && d.labelSearchPlaceholder) input.setAttribute('placeholder', d.labelSearchPlaceholder);
    var hints = [d.labelSearchClose, d.labelSearchNavigate, d.labelSearchOpen];
    document.querySelectorAll('.ssg-search-footer > span').forEach(function (hint, i) {
      var last = hint.lastChild;
      if (hints[i] && last && last.nodeType === 3) last.nodeValue = ' ' + hints[i];
    });
    var keys = [d.labelKeyEscape, null, d.labelKeyEnter];
    document.querySelectorAll('.ssg-search-footer > span > kbd:first-child').forEach(function (kbd, i) {
      if (keys[i]) kbd.textContent = keys[i];
    });
  }

  function localStatus(text, d) {
    if (text === 'No results found') return d.labelSearchNone;
    var m = /^(\d+) results? found$/.exec(text);
    if (!m) return null;
    var tpl = m[1] === '1' ? d.labelSearchCountOne : d.labelSearchCount;
    return tpl ? tpl.replace('%n', m[1]) : null;
  }

  function relabelStatus(d) {
    var status = document.getElementById('ssg-sr-status');
    var next = status ? localStatus(status.textContent, d) : null;
    if (next && next !== status.textContent) status.textContent = next;
  }

  /* The generator's own message does not interpolate the query, so the
     query is read from the field instead. */
  function relabelNoResults(d) {
    var none = document.querySelector('#ssg-search-results .ssg-no-results');
    var input = document.getElementById('ssg-search-input');
    if (!none || !input || !d.labelSearchNoneFor) return;
    if (!/^No results for /.test(none.textContent)) return;
    var text = d.labelSearchNoneFor.replace('%q', input.value.trim());
    if (text !== none.textContent) none.textContent = text;
  }

  function initSearchLabels() {
    var d = labels();
    if (!d.labelSearch) return;
    relabelSearchChrome(d);
    var box = document.getElementById('ssg-search-box');
    if (!box || typeof MutationObserver !== 'function') return;
    new MutationObserver(function () { relabelStatus(d); relabelNoResults(d); })
      .observe(box, { childList: true, subtree: true, characterData: true });
  }

  /* The generator wraps Markdown tables in a scroll region named in
     English; the page's front matter names it in the page's language. */
  function relabelTableRegions() {
    var text = labels().labelTableScroll;
    if (!text) return;
    document.querySelectorAll('.ssg-table-scroll[aria-label]').forEach(function (el) {
      el.setAttribute('aria-label', text);
    });
  }

  function init() {
    placeSearch();
    initSearchLabels();
    initScrollRegions();
    relabelTableRegions();
    initThemeToggle();
    initNavigationDrawer();
  }

  placeSearch();
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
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
