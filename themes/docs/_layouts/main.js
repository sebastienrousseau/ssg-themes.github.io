/* Progressive enhancement only. Without JavaScript the navigation is a
 * plain list, code tabs show every panel with its label, the colour scheme
 * follows the system and the search field is hidden: nothing here is
 * required to read the docs. */
(function () {
  "use strict";

  var root = document.documentElement;
  var doc = document.getElementById("main") || document.body;
  var labelCopy = doc.getAttribute("data-label-copy") || "Copy";
  var labelCopied = doc.getAttribute("data-label-copied") || "Copied";

  /* ---- measured masthead: scroll padding follows its real height ---- */
  var head = document.querySelector(".masthead");
  function syncChrome() {
    if (!head) return;
    var h = head.getBoundingClientRect().height;
    root.style.setProperty("--masthead-h", Math.ceil(h) + "px");
    root.style.setProperty("--masthead-pos", h > window.innerHeight * 0.25 ? "relative" : "sticky");
  }
  syncChrome();
  window.addEventListener("resize", syncChrome, { passive: true });

  /* 2.4.12: an element taller than the viewport is judged visible and not
   * scrolled, leaving its top under the sticky bar. */
  document.addEventListener("focusin", function (event) {
    var el = event.target;
    if (!el || !head || typeof el.getBoundingClientRect !== "function" || head.contains(el)) return;
    var pos = window.getComputedStyle(head).position;
    if (pos !== "sticky" && pos !== "fixed") return;
    var clear = head.getBoundingClientRect().bottom + 8;
    var top = el.getBoundingClientRect().top;
    if (top < clear) window.scrollBy(0, top - clear);
  });

  /* ---- disclosures: mobile menu and mobile search row ---- */
  function disclosure(btn, target, cls, after) {
    if (!btn || !target) return;
    btn.addEventListener("click", function () {
      var on = target.classList.toggle(cls);
      btn.setAttribute("aria-expanded", on ? "true" : "false");
      syncChrome();
      if (after) after(on);
    });
  }
  var find = document.querySelector("[data-find]");
  var findInput = find && find.querySelector("input");
  var findToggle = document.getElementById("find-toggle");
  disclosure(document.getElementById("nav-toggle"), document.getElementById("site-nav"), "is-open");
  disclosure(findToggle, find, "is-shown", function (on) { if (on && findInput) findInput.focus(); });

  /* ---- side navigation and contents fold on narrow screens ---- */
  var folds = document.querySelectorAll("details.fold");
  var narrow = window.matchMedia("(max-width: 56rem)");
  var mid = window.matchMedia("(max-width: 80rem)");
  function syncFolds() {
    for (var i = 0; i < folds.length; i++) {
      var q = folds[i].classList.contains("doc-toc") ? mid : narrow;
      folds[i].open = !q.matches;
    }
  }
  syncFolds();
  if (narrow.addEventListener) {
    narrow.addEventListener("change", syncFolds);
    mid.addEventListener("change", syncFolds);
  }

  /* ---- search: one field, loaded on first use ---- */
  function safeSameOriginUrl(raw, extRe) {
    if (!raw) return null;
    try {
      var u = new URL(raw, window.location.origin);
      if ((u.protocol !== "https:" && u.protocol !== "http:") || u.origin !== window.location.origin) {
        return null;
      }
      if (extRe && !extRe.test(u.pathname)) return null;
      return u.href;
    } catch (e) {
      return null;
    }
  }
  var engine = null;
  var waiting = [];
  function loadEngine(then) {
    if (window.DocsFind) { if (then) then(); return; }
    if (then) waiting.push(then);
    if (engine) return;
    var src = safeSameOriginUrl(find && find.getAttribute("data-engine"), /\.js$/);
    if (!src) return;
    engine = document.createElement("script");
    engine.src = src;
    engine.onload = function () { while (waiting.length) waiting.shift()(); };
    document.head.appendChild(engine);
  }
  function openFind() {
    if (!find) return;
    if (findToggle && window.getComputedStyle(findToggle).display !== "none" && !find.classList.contains("is-shown")) {
      findToggle.click();
    }
    findInput.focus();
  }
  if (find && findInput) {
    findInput.addEventListener("focus", function () { loadEngine(); }, { once: true });
    var isMac = /Mac|iPhone|iPad/.test(navigator.platform || "");
    var keys = document.querySelectorAll("[data-kbd]");
    for (var k = 0; k < keys.length; k++) if (isMac) keys[k].textContent = "\u2318 K";
    document.addEventListener("keydown", function (e) {
      var t = e.target, typing = t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName));
      if ((e.key === "k" || e.key === "K") && (e.metaKey || e.ctrlKey)) { e.preventDefault(); openFind(); }
      else if (e.key === "/" && !typing && !e.metaKey && !e.ctrlKey && !e.altKey) { e.preventDefault(); openFind(); }
    });
    var askers = document.querySelectorAll("[data-ask]");
    for (var a = 0; a < askers.length; a++) {
      askers[a].addEventListener("click", function () {
        var q = this.getAttribute("data-ask");
        openFind();
        loadEngine(function () { window.DocsFind.ask(q); });
      });
    }
  }

  /* ---- copy buttons ---- */
  var live = document.createElement("p");
  live.className = "visually-hidden";
  live.setAttribute("aria-live", "polite");
  document.body.appendChild(live);

  function confirm(b, label) {
    var was = b.textContent;
    b.textContent = labelCopied;
    live.textContent = labelCopied;
    setTimeout(function () { b.textContent = label || was; live.textContent = ""; }, 2000);
  }
  function copyButton(getText) {
    var b = document.createElement("button");
    b.type = "button";
    b.className = "copy-btn";
    b.textContent = labelCopy;
    b.addEventListener("click", function () {
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(getText().replace(/\s+$/, "")).then(function () { confirm(b, labelCopy); });
    });
    return b;
  }

  /* Copy page: the Markdown copy the build script wrote beside the page. */
  var pageCopy = document.querySelector("[data-copy-md]");
  if (pageCopy) {
    pageCopy.addEventListener("click", function () {
      var mdUrl = safeSameOriginUrl(pageCopy.getAttribute("data-copy-md"), /\.md$/);
      if (!mdUrl) return;
      var label = pageCopy.textContent;
      fetch(mdUrl, { credentials: "same-origin" })
        .then(function (r) { if (!r.ok) throw new Error(String(r.status)); return r.text(); })
        .then(function (md) { return navigator.clipboard.writeText(md); })
        .then(function () { confirm(pageCopy, label); })
        .catch(function () { window.location.assign(mdUrl); });
    });
  }

  /* ---- code tabs: one tablist, panels hidden but for the selected ---- */
  var sets = document.querySelectorAll("[data-tabs]");
  for (var s = 0; s < sets.length; s++) buildTabs(sets[s], s);

  function buildTabs(set, n) {
    var panels = set.querySelectorAll(".tab-panel");
    var list = document.createElement("div");
    list.className = "tab-list";
    list.setAttribute("role", "tablist");
    var tabs = [];
    for (var i = 0; i < panels.length; i++) {
      var label = panels[i].querySelector(".tab-label");
      var t = document.createElement("button");
      t.type = "button";
      t.id = "tab-" + n + "-" + i;
      t.setAttribute("role", "tab");
      t.setAttribute("aria-controls", "panel-" + n + "-" + i);
      t.textContent = label ? label.textContent : String(i + 1);
      panels[i].id = "panel-" + n + "-" + i;
      panels[i].setAttribute("role", "tabpanel");
      panels[i].setAttribute("aria-labelledby", t.id);
      list.appendChild(t);
      tabs.push(t);
    }
    function select(idx, focus) {
      for (var j = 0; j < tabs.length; j++) {
        var on = j === idx;
        tabs[j].setAttribute("aria-selected", on ? "true" : "false");
        tabs[j].tabIndex = on ? 0 : -1;
        panels[j].hidden = !on;
      }
      if (focus) tabs[idx].focus();
    }
    list.addEventListener("click", function (e) {
      var i = tabs.indexOf(e.target);
      if (i > -1) select(i, false);
    });
    list.addEventListener("keydown", function (e) {
      var i = tabs.indexOf(document.activeElement);
      if (i < 0) return;
      if (e.key === "ArrowRight") select((i + 1) % tabs.length, true);
      else if (e.key === "ArrowLeft") select((i - 1 + tabs.length) % tabs.length, true);
      else return;
      e.preventDefault();
    });
    // The copy button sits beside the tablist, not in it: a tablist may
    // only own tabs.
    var bar = document.createElement("div");
    bar.className = "tab-bar";
    bar.appendChild(list);
    bar.appendChild(copyButton(function () {
      for (var j = 0; j < panels.length; j++) if (!panels[j].hidden) return panels[j].querySelector("pre").textContent;
      return "";
    }));
    set.insertBefore(bar, set.firstChild);
    set.classList.add("is-ready");
    select(0, false);
  }

  /* Every other code block gets a bar with its language and a copy button. */
  var pres = document.querySelectorAll(".prose pre, .term pre, .console-res pre");
  for (var p = 0; p < pres.length; p++) {
    var pre = pres[p];
    if (pre.closest("[data-tabs]")) continue;
    var bar = pre.parentNode.querySelector(".term-bar");
    if (!bar) {
      var wrap = document.createElement("div");
      wrap.className = "code-wrap";
      pre.parentNode.insertBefore(wrap, pre);
      bar = document.createElement("div");
      bar.className = "code-bar";
      var code = pre.querySelector("code");
      var lang = document.createElement("span");
      lang.textContent = (code && code.getAttribute("data-lang")) || "";
      bar.appendChild(lang);
      wrap.appendChild(bar);
      wrap.appendChild(pre);
    }
    bar.appendChild(copyButton(function (el) {
      return function () { return el.textContent; };
    }(pre)));
  }

  /* ---- contents: mark the section being read ---- */
  var tocLinks = document.querySelectorAll(".toc-list a");
  if (tocLinks.length && "IntersectionObserver" in window) {
    var byId = {};
    for (var l = 0; l < tocLinks.length; l++) byId[tocLinks[l].getAttribute("href").slice(1)] = tocLinks[l];
    var spy = new IntersectionObserver(function (entries) {
      for (var e = 0; e < entries.length; e++) {
        if (!entries[e].isIntersecting) continue;
        for (var id in byId) byId[id].removeAttribute("aria-current");
        var hit = byId[entries[e].target.id];
        if (hit) hit.setAttribute("aria-current", "location");
      }
    }, { rootMargin: "0px 0px -70% 0px" });
    for (var hid in byId) {
      var target = document.getElementById(hid);
      if (target) spy.observe(target);
    }
  }

  /* ---- colour scheme: system, light, dark ---- */
  var mode = document.getElementById("mode-toggle");
  var state = document.getElementById("mode-state");
  if (!mode || !state) return;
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
      try { localStorage.removeItem("docs-theme"); } catch (e) {}
    } else {
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("docs-theme", next); } catch (e) {}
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
