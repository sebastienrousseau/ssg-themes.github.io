/* Progressive enhancement only. Without JavaScript the navigation is a
 * plain list and the colour scheme follows the system: nothing here is
 * required to read the blog. */
(function () {
  "use strict";

  var root = document.documentElement;

  /* Measured layout chrome. The masthead's height depends on how many rows
   * it wraps to, which depends on how long the translated labels are, and
   * the generator injects its search button after load as position:fixed.
   * Both are measured rather than assumed, so anchor offsets stay correct
   * at any width and in any language. */
  function syncChrome() {
    var head = document.querySelector(".masthead");
    if (head) {
      var h = head.getBoundingClientRect().height;
      root.style.setProperty("--masthead-h", Math.ceil(h) + "px");
      root.style.setProperty(
        "--masthead-pos",
        h > window.innerHeight * 0.25 ? "relative" : "sticky"
      );
    }
    var btn = document.getElementById("ssg-search-btn");
    var tools = document.querySelector(".masthead-tools");
    if (btn && tools && btn.parentNode !== tools) {
      /* Adopting the button into the header takes it out of the fixed layer,
       * where it could sit on top of focused content. */
      tools.appendChild(btn);
    }
  }

  syncChrome();
  window.addEventListener("resize", syncChrome, { passive: true });
  if (window.ResizeObserver && document.querySelector(".masthead")) {
    new ResizeObserver(syncChrome).observe(document.querySelector(".masthead"));
  }
  if (window.MutationObserver) {
    var mo = new MutationObserver(function () {
      if (document.getElementById("ssg-search-btn")) { syncChrome(); mo.disconnect(); }
    });
    mo.observe(document.body, { childList: true, subtree: true });
    setTimeout(function () { mo.disconnect(); }, 10000);
  }

  /* 2.4.12 for elements taller than the viewport. scroll-padding-top only
   * applies when the browser decides to scroll at all; an element taller
   * than the screen is always partly in view, so focus leaves its top edge
   * under the sticky masthead. */
  document.addEventListener("focusin", function (event) {
    var el = event.target;
    if (!el || typeof el.getBoundingClientRect !== "function") return;
    var head = document.querySelector(".masthead");
    if (!head) return;
    var pos = window.getComputedStyle(head).position;
    if (pos !== "sticky" && pos !== "fixed") return;
    var clear = head.getBoundingClientRect().bottom + 8;
    var top = el.getBoundingClientRect().top;
    if (top < clear) window.scrollBy(0, top - clear);
  });

  var toggle = document.getElementById("nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* Copy link. Shown only where the Clipboard API exists, so a reader never
   * meets a button that does nothing; the share links above it need no
   * script and send no request until the reader follows one. */
  var copy = document.querySelector(".share-copy");
  var status = document.querySelector(".share-status");
  if (copy && navigator.clipboard && window.isSecureContext) {
    copy.hidden = false;
    copy.addEventListener("click", function () {
      navigator.clipboard.writeText(copy.getAttribute("data-url")).then(function () {
        if (status) status.textContent = copy.getAttribute("data-done");
      });
    });
  }

  var mode = document.getElementById("mode-toggle");
  var state = document.getElementById("mode-state");
  if (!mode || !state) return;

  /* The cycle includes "system" deliberately: a two-way switch gives no way
   * back to following the operating system once it has been touched. */
  var order = ["system", "light", "dark"];
  var labels = {
    system: state.textContent.trim(),
    light: mode.getAttribute("data-label-light") || "Light",
    dark: mode.getAttribute("data-label-dark") || "Dark"
  };

  function current() {
    var set = root.getAttribute("data-theme");
    return set === "light" || set === "dark" ? set : "system";
  }

  function apply(next) {
    if (next === "system") {
      root.removeAttribute("data-theme");
      try { localStorage.removeItem("blog-theme"); } catch (e) {}
    } else {
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("blog-theme", next); } catch (e) {}
    }
    state.textContent = labels[next];
  }

  state.textContent = labels[current()];
  mode.addEventListener("click", function () {
    apply(order[(order.indexOf(current()) + 1) % order.length]);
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
