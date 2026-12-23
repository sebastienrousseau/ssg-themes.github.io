(function () {
  'use strict';
  var root = document.documentElement;
  var toggle = document.getElementById('navToggle');
  var menu = document.getElementById('navMenu');
  var mode = document.getElementById('mode-toggle');
  var state = document.getElementById('mode-state');

  function setMenu(open) {
    if (!toggle || !menu) return;
    toggle.setAttribute('aria-expanded', String(open));
    menu.setAttribute('data-open', String(open));
  }

  if (toggle && menu) {
    setMenu(false);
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

  if (mode && state) {
    var order = ['system', 'light', 'dark'];
    var labels = { system: state.dataset.labelSystem, light: mode.dataset.labelLight, dark: mode.dataset.labelDark };
    function current() {
      var value = root.getAttribute('data-theme');
      return value === 'light' || value === 'dark' ? value : 'system';
    }
    function apply(value) {
      if (value === 'system') {
        root.removeAttribute('data-theme');
        try { localStorage.removeItem('theme'); } catch (error) { /* no-op */ }
      } else {
        root.setAttribute('data-theme', value);
        try { localStorage.setItem('theme', value); } catch (error) { /* no-op */ }
      }
      state.textContent = labels[value];
    }
    state.textContent = labels[current()];
    mode.addEventListener('click', function () {
      apply(order[(order.indexOf(current()) + 1) % order.length]);
    });
  }

  /*
   * SSG adds its search widget after the theme script. Adopt the trigger into
   * the navigation row so it cannot cover adjacent controls or focused page
   * content. On compact layouts it becomes the final control in the disclosed
   * mobile menu instead of floating above the document.
   */
  /*
   * The generator labels its search widget in English on every locale. The
   * page's own words arrive as data-search-* attributes on the navigation,
   * rendered from front matter, and replace the static labels here; the
   * result counts it writes later are rewritten as they appear.
   */
  function setText(node, text) {
    if (node && text && node.textContent !== text) node.textContent = text;
  }
  function relabelHints(words) {
    var hints = document.querySelectorAll('.ssg-search-footer > span');
    [words.searchClose, words.searchNavigate, words.searchOpen].forEach(function (word, i) {
      var hint = hints[i];
      var last = hint && hint.lastChild;
      if (word && last && last.nodeType === 3) last.textContent = ' ' + word;
    });
    [words.searchKeyEscape, null, words.searchKeyEnter].forEach(function (key, i) {
      setText(hints[i] && key ? hints[i].querySelector('kbd') : null, key);
    });
  }
  function relabelStatus(words, input) {
    var none = document.querySelector('#ssg-search-results .ssg-no-results');
    if (none && input) setText(none, words.searchNoneFor + ' ' + words.searchQuoteOpen + input.value.trim() + words.searchQuoteClose);
    var status = document.getElementById('ssg-sr-status');
    if (!status) return;
    var found = /^(\d+) results? found$/.exec(status.textContent);
    if (found) setText(status, found[1] + ' ' + (found[1] === '1' ? words.searchFoundOne : words.searchFoundMany));
    else if (status.textContent === 'No results found') setText(status, words.searchNone);
  }
  function localiseSearch(button) {
    var words = menu.dataset;
    if (!words.search || button.dataset.localised) return;
    button.dataset.localised = 'true';
    var input = document.getElementById('ssg-search-input');
    var overlay = document.getElementById('ssg-search-overlay');
    button.setAttribute('aria-label', words.search);
    setText(button.querySelector('span'), words.search);
    if (overlay) overlay.setAttribute('aria-label', words.search);
    if (input) {
      input.setAttribute('aria-label', words.search);
      input.setAttribute('placeholder', words.searchPlaceholder);
    }
    relabelHints(words);
    var box = document.getElementById('ssg-search-box');
    if (box) {
      new MutationObserver(function () { relabelStatus(words, input); })
        .observe(box, { childList: true, subtree: true, characterData: true });
    }
  }

  if (menu && typeof MutationObserver === 'function') {
    var searchObserver;
    function placeSearch() {
      var button = document.getElementById('ssg-search-btn');
      if (!button) return false;
      if (button.parentNode !== menu) menu.appendChild(button);
      button.style.position = 'static';
      button.style.inset = 'auto';
      button.style.boxShadow = 'none';
      localiseSearch(button);
      return true;
    }
    if (!placeSearch()) {
      searchObserver = new MutationObserver(function () {
        if (placeSearch()) searchObserver.disconnect();
      });
      searchObserver.observe(document.body, { childList: true, subtree: true });
    }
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
