/*!
 * Banking behaviour. Every control is present and usable in the markup
 * before this file runs (see the no-js rules in styles.css); this only
 * upgrades them. Visible strings come from data attributes the layouts
 * fill from front matter, so nothing here is language-specific.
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

  function each(selector, fn, scope) {
    Array.prototype.forEach.call((scope || document).querySelectorAll(selector), fn);
  }

  /* Older generator releases inject the search trigger at the end of the
     body instead of replacing the slot. */
  function placeSearch() {
    var slot = document.querySelector('[data-ssg-search]');
    var button = document.getElementById('ssg-search-btn');
    if (slot && button) slot.replaceWith(button);
  }

  /* ---- the menu disclosure (below the desktop breakpoint) ---- */
  function initNav() {
    var toggle = document.getElementById('navToggle');
    var menu = document.getElementById('navMenu');
    if (!toggle || !menu) return;

    function setNav(open) {
      toggle.setAttribute('aria-expanded', String(open));
      menu.setAttribute('data-open', String(open));
    }
    setNav(false);

    toggle.addEventListener('click', function () {
      setNav(toggle.getAttribute('aria-expanded') !== 'true');
    });
    menu.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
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
    var wide = window.matchMedia('(min-width: 1181px)');
    if (typeof wide.addEventListener === 'function') {
      wide.addEventListener('change', function (mq) { if (mq.matches) setNav(false); });
    }
  }

  /* ---- submenu disclosures: click toggles, Escape closes and returns
     focus, a click elsewhere closes them all. Hover stays pure CSS. ---- */
  function initSubmenus() {
    var toggles = Array.prototype.slice.call(document.querySelectorAll('.ap-sub-toggle'));
    if (!toggles.length) return;

    function closeAll(except) {
      toggles.forEach(function (t) { if (t !== except) t.setAttribute('aria-expanded', 'false'); });
    }
    toggles.forEach(function (t) {
      t.addEventListener('click', function () {
        var open = t.getAttribute('aria-expanded') === 'true';
        closeAll(t);
        t.setAttribute('aria-expanded', open ? 'false' : 'true');
      });
    });
    document.addEventListener('keydown', function (event) {
      if (event.key !== 'Escape') return;
      var open = toggles.filter(function (t) { return t.getAttribute('aria-expanded') === 'true'; })[0];
      if (open) {
        open.setAttribute('aria-expanded', 'false');
        open.focus();
      }
    });
    document.addEventListener('click', function (event) {
      if (!event.target.closest('.has-sub')) closeAll(null);
    });
  }

  /* ---- mode control: system, light, dark. "System" is the absence of
     both the attribute and the stored value, which is what
     theme-init.js expects. ---- */
  function initMode() {
    var root = document.documentElement;
    var mode = document.getElementById('mode-toggle');
    var modeState = document.getElementById('mode-state');
    if (!mode || !modeState) return;

    var order = ['system', 'light', 'dark'];
    var labels = {
      system: modeState.getAttribute('data-label-system') || modeState.textContent.trim(),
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
        /* Storage unavailable: the choice applies to this page only. */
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

  /* ---- the current page, marked in the primary menu ---- */
  function markCurrent() {
    var here = window.location.pathname.replace(/\/+$/, '') + '/';
    each('.ap-menu a', function (a) {
      if (a.getAttribute('href') === here) a.setAttribute('aria-current', 'page');
    });
  }

  /* ---- back to top ---- */
  function initToTop() {
    var toTop = document.getElementById('toTop');
    if (!toTop) return;
    function onScroll() { toTop.hidden = window.scrollY < 900; }
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
    toTop.addEventListener('click', function () {
      var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      window.scrollTo({ top: 0, behavior: still ? 'auto' : 'smooth' });
    });
  }

  /* ---- a copy control on every code block in the article ---- */
  function initCopy(labels) {
    if (!navigator.clipboard) return;
    each('.content-body pre', function (pre) {
      if (pre.querySelector('.code-copy-btn') || pre.closest('[data-no-copy]')) return;
      var btn = document.createElement('button');
      btn.className = 'code-copy-btn';
      btn.type = 'button';
      btn.textContent = labels.copy;
      btn.setAttribute('aria-label', labels.copyAria);
      btn.addEventListener('click', function () {
        var code = pre.querySelector('code') || pre;
        navigator.clipboard.writeText(code.innerText || code.textContent).then(function () {
          btn.textContent = labels.copied;
          btn.setAttribute('data-copied', 'true');
          setTimeout(function () {
            btn.textContent = labels.copy;
            btn.removeAttribute('data-copied');
          }, 2000);
        });
      });
      pre.appendChild(btn);
    });
  }

  /* ---- in-page contents for a long article (three or more sections) ---- */
  function initToc(labels) {
    var article = document.querySelector('.content-body');
    if (!article || !labels.toc) return;
    var headings = article.querySelectorAll('h2');
    if (headings.length < 3) return;

    var box = document.createElement('nav');
    box.className = 'on-page-toc';
    box.setAttribute('aria-label', labels.toc);
    var title = document.createElement('p');
    title.className = 'on-page-toc-title';
    title.textContent = labels.toc;
    box.appendChild(title);
    var list = document.createElement('ul');
    Array.prototype.forEach.call(headings, function (h2, index) {
      if (!h2.id) h2.id = 'section-' + (index + 1);
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = '#' + h2.id;
      a.textContent = h2.textContent.replace(/#/g, '').trim();
      li.appendChild(a);
      list.appendChild(li);
    });
    box.appendChild(list);
    headings[0].parentNode.insertBefore(box, headings[0]);
  }

  ready(function () {
    var data = document.body.dataset;
    var labels = {
      copy: data.labelCopy || 'Copy',
      copied: data.labelCopied || 'Copied',
      copyAria: data.labelCopyAria || data.labelCopy || 'Copy',
      toc: data.labelToc || ''
    };
    placeSearch();
    initNav();
    initSubmenus();
    initMode();
    markCurrent();
    initToTop();
    initCopy(labels);
    initToc(labels);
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
