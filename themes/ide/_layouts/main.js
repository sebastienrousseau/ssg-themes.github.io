(function () {
  "use strict";
  if (window.__theme_inited) return;
  window.__theme_inited = true;

  /* Older SSG releases emit the search trigger at a fixed viewport position
     instead of replacing the declared header slot. Normalise both generator
     behaviours before interaction begins. */
  var searchSlot = document.querySelector("[data-ssg-search]");
  var searchButton = document.getElementById("ssg-search-btn");
  if (searchSlot && searchButton) searchSlot.replaceWith(searchButton);

  /* Three states, not two: "system" is the absence of data-theme, so a
     visitor can hand the choice back to the operating system. The previous
     two-way switch stamped data-theme on the first click and never removed
     it. The mode icon is rendered by CSS so its dimensions are reserved
     before this deferred script runs, preventing a header layout shift. */
  var ORDER = ["system", "light", "dark"];

  function currentMode() {
    var set = document.documentElement.getAttribute("data-theme");
    return set === "light" || set === "dark" ? set : "system";
  }

  function labelFor(mode, btn, state) {
    if (mode === "system") return state ? state.getAttribute("data-label-system") || "System" : "System";
    return btn.getAttribute("data-label-" + mode) || (mode === "light" ? "Light" : "Dark");
  }

  function setMode(mode) {
    if (mode === "system") {
      document.documentElement.removeAttribute("data-theme");
      try { localStorage.removeItem("theme"); } catch (e) {}
    } else {
      document.documentElement.setAttribute("data-theme", mode);
      try { localStorage.setItem("theme", mode); } catch (e) {}
    }
    var btn = document.getElementById("mode-toggle");
    if (!btn) return;
    var state = document.getElementById("mode-state");
    if (state) state.textContent = labelFor(mode, btn, state);
  }

  setMode(currentMode());

  document.addEventListener("click", function (e) {
    var btn = e.target.closest("#mode-toggle");
    if (!btn) return;
    setMode(ORDER[(ORDER.indexOf(currentMode()) + 1) % ORDER.length]);
  });


  document.addEventListener("click", function (e) {
    var toggle = e.target.closest("#navToggle");
    if (!toggle) return;
    var menu = document.getElementById("navMenu");
    if (menu) {
      var expanded = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!expanded));
      menu.classList.toggle("is-open");
    }
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      var menu = document.getElementById("navMenu");
      var toggle = document.getElementById("navToggle");
      if (menu && menu.classList.contains("is-open")) {
        menu.classList.remove("is-open");
        if (toggle) {
          toggle.setAttribute("aria-expanded", "false");
          toggle.focus();
        }
      }
    }
  });

  document.addEventListener("click", function (e) {
    var link = e.target.closest('a[href^="#"]');
    if (!link) return;
    var href = link.getAttribute("href");
    if (!href || href === "#") return;
    var target = document.querySelector(href);
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: "smooth" });
      if (history.pushState) {
        history.pushState(null, null, href);
      }
      var menu = document.getElementById("navMenu");
      var toggle = document.getElementById("navToggle");
      if (menu && menu.classList.contains("is-open")) {
        menu.classList.remove("is-open");
        if (toggle) toggle.setAttribute("aria-expanded", "false");
      }
    }
  });

  /* Copy buttons for install commands. Built here rather than written in
     the page so a reader without JavaScript never meets a dead control.
     Labels come from the list's data attributes, so each language keeps
     its own wording. */
  document.querySelectorAll("[data-copy-label]").forEach(function (list) {
    var label = list.getAttribute("data-copy-label");
    var done = list.getAttribute("data-copied-label") || label;
    list.querySelectorAll("pre > code").forEach(function (code) {
      if (!navigator.clipboard) return;
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "copy-btn";
      btn.textContent = label;
      var row = code.parentNode.parentNode;
      var what = row.getAttribute("data-cmd");
      if (what) btn.setAttribute("aria-label", label + ": " + what);
      btn.addEventListener("click", function () {
        navigator.clipboard.writeText(code.textContent.trim()).then(function () {
          btn.textContent = done;
          setTimeout(function () { btn.textContent = label; }, 2000);
        }, function () {});
      });
      row.appendChild(btn);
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
