/* Progressive enhancement only. Without JavaScript the navigation is a
 * plain list, code tabs show every panel with its label, and the colour
 * scheme follows the system: nothing here is required to read the docs. */
(function () {
  "use strict";

  var root = document.documentElement;
  var doc = document.getElementById("main") || document.body;
  var labelCopy = doc.getAttribute("data-label-copy") || "Copy";
  var labelCopied = doc.getAttribute("data-label-copied") || "Copied";

  /* ---- measured masthead --------------------------------------------
   * Its height depends on how the translated labels wrap, so it is
   * measured rather than assumed, and scroll padding follows it. */
  function syncChrome() {
    var head = document.querySelector(".masthead");
    if (head) {
      var h = head.getBoundingClientRect().height;
      root.style.setProperty("--masthead-h", Math.ceil(h) + "px");
      root.style.setProperty("--masthead-pos", h > window.innerHeight * 0.25 ? "relative" : "sticky");
    }
    var btn = document.getElementById("ssg-search-btn");
    var tools = document.querySelector(".masthead-tools");
    if (btn && tools && btn.parentNode !== tools) tools.insertBefore(btn, tools.firstChild);
  }
  syncChrome();
  window.addEventListener("resize", syncChrome, { passive: true });
  if (window.MutationObserver) {
    var mo = new MutationObserver(function () {
      if (document.getElementById("ssg-search-btn")) { syncChrome(); mo.disconnect(); }
    });
    mo.observe(document.body, { childList: true, subtree: true });
    setTimeout(function () { mo.disconnect(); }, 10000);
  }

  /* 2.4.12 for elements taller than the viewport: the browser judges them
   * visible and does not scroll, leaving their top under a sticky bar. */
  document.addEventListener("focusin", function (event) {
    var el = event.target;
    var head = document.querySelector(".masthead");
    if (!el || !head || typeof el.getBoundingClientRect !== "function") return;
    var pos = window.getComputedStyle(head).position;
    if (pos !== "sticky" && pos !== "fixed") return;
    var clear = head.getBoundingClientRect().bottom + 8;
    var top = el.getBoundingClientRect().top;
    if (top < clear) window.scrollBy(0, top - clear);
  });

  /* ---- mobile menu -------------------------------------------------- */
  var toggle = document.getElementById("nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* ---- side navigation and contents fold on narrow screens --------- */
  var folds = document.querySelectorAll("details.fold");
  var narrow = window.matchMedia("(max-width: 56rem)");
  var mid = window.matchMedia("(max-width: 75rem)");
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

  /* ---- search triggers ---------------------------------------------- */
  var isMac = /Mac|iPhone|iPad/.test(navigator.platform || "");
  var keys = document.querySelectorAll("[data-kbd]");
  for (var k = 0; k < keys.length; k++) if (isMac) keys[k].textContent = "\u2318 K";
  var openers = document.querySelectorAll("[data-search-open]");
  for (var o = 0; o < openers.length; o++) {
    openers[o].addEventListener("click", function () {
      var b = document.getElementById("ssg-search-btn");
      if (b) b.click();
    });
  }

  /* ---- copy buttons ------------------------------------------------- */
  var live = document.createElement("p");
  live.className = "visually-hidden";
  live.setAttribute("aria-live", "polite");
  document.body.appendChild(live);

  function copyButton(getText) {
    var b = document.createElement("button");
    b.type = "button";
    b.className = "copy-btn";
    b.textContent = labelCopy;
    b.addEventListener("click", function () {
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(getText().replace(/\s+$/, "")).then(function () {
        b.textContent = labelCopied;
        live.textContent = labelCopied;
        setTimeout(function () { b.textContent = labelCopy; live.textContent = ""; }, 2000);
      });
    });
    return b;
  }

  /* ---- code tabs: one tablist, panels hidden but for the selected --- */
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

  /* Every other code block in an article gets a bar with its language
   * and a copy button. */
  var pres = document.querySelectorAll(".prose pre, .term pre");
  for (var p = 0; p < pres.length; p++) {
    var pre = pres[p];
    if (pre.closest("[data-tabs]")) continue;
    var bar;
    if (pre.closest(".term")) {
      bar = pre.parentNode.querySelector(".term-bar");
    } else {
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
    if (bar) bar.appendChild(copyButton(function (el) {
      return function () { return el.textContent; };
    }(pre)));
  }

  /* ---- colour scheme: system, light, dark --------------------------- */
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
