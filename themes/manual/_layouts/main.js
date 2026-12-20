/* SPDX-License-Identifier: MIT
 * Manual theme: the in-page contents list of guide pages, the measured
 * masthead, the menu toggle, the System / Light / Dark mode control, and the
 * opt-in reader tools: copy buttons on code, Copy page as Markdown and the
 * arrow-key pager. */

/* "On this page": the h2 and h3 headings of a guide page, linked by the
 * ids scripts/anchor_headings.py gives them at build time. Without
 * JavaScript the list stays hidden and nothing is lost. */
(function () {
  "use strict";
  var toc = document.querySelector(".doc-toc");
  var list = toc && toc.querySelector(".toc-list");
  if (!list) return;
  var heads = document.querySelectorAll(".prose h2[id], .prose h3[id]");
  for (var i = 0; i < heads.length; i++) {
    var li = document.createElement("li");
    var a = document.createElement("a");
    a.href = "#" + heads[i].id;
    a.textContent = heads[i].textContent;
    if (heads[i].tagName === "H3") li.className = "toc-sub";
    li.appendChild(a);
    list.appendChild(li);
  }
  if (heads.length > 1) toc.hidden = false;
})();

/* Progressive enhancement only. Without JavaScript the navigation is a
 * plain list and the colour scheme follows the system: nothing here is
 * required to read the documentation. */
(function () {
  "use strict";

  var root = document.documentElement;

  /* ---- measured layout chrome -------------------------------------------
   * Two offsets cannot be known from the stylesheet. The masthead's height
   * depends on how many rows it wraps to, which depends on the length of the
   * translated labels; and the generator injects its search button after load
   * as position:fixed, so its size is not ours to declare. Both were
   * hardcoded in rem, and both were wrong: the masthead measured 69px at
   * 1280 and 236px at 320 while headings assumed a fixed 5.5rem, so a
   * contents link on a phone landed the heading underneath the header.
   * Measuring them keeps 2.4.11 and 2.4.12 true at any width, in any
   * language, without the theme needing to know either in advance. */
  function syncChrome() {
    var head = document.querySelector(".masthead");
    if (head) {
      var h = head.getBoundingClientRect().height;
      root.style.setProperty("--masthead-h", Math.ceil(h) + "px");
      // A sticky bar taller than a quarter of the viewport takes more
      // reading room than the convenience is worth. It becomes relative
      // rather than static so it still positions the search button.
      root.style.setProperty(
        "--masthead-pos",
        h > window.innerHeight * 0.25 ? "relative" : "sticky"
      );
    }
    var btn = document.getElementById("ssg-search-btn");
    var tools = document.querySelector(".masthead-tools");
    if (btn && tools) {
      // Adopting the button into the header takes it out of the fixed layer,
      // so it can no longer sit on top of focused content, and frees the
      // strip the header was reserving for it. The gutter is released
      // whoever moved the button: the build may already have placed it in
      // the tool row, which left the strip reserved beside an empty edge.
      if (!tools.contains(btn)) tools.appendChild(btn);
      root.style.setProperty("--search-gutter", "0px");
    }
  }

  syncChrome();
  window.addEventListener("resize", syncChrome, { passive: true });
  if (window.ResizeObserver && document.querySelector(".masthead")) {
    new ResizeObserver(syncChrome).observe(document.querySelector(".masthead"));
  }
  // The search button is injected after load, so watch for it rather than
  // assuming it is present when this runs.
  if (window.MutationObserver) {
    var mo = new MutationObserver(function () {
      if (document.getElementById("ssg-search-btn")) { syncChrome(); mo.disconnect(); }
    });
    mo.observe(document.body, { childList: true, subtree: true });
    setTimeout(function () { mo.disconnect(); }, 10000);
  }

})();

(function () {
  "use strict";

  /* 2.4.12 for elements taller than the viewport.
   *
   * scroll-padding-top only applies when the browser decides to scroll at
   * all. An element taller than the screen is always partly in view, so on
   * focus the browser judges it visible and does not scroll - leaving its top
   * edge, and the start of its focus ring, underneath the sticky masthead.
   * The generator turns any wide table into a focusable scroll region, and
   * the criteria tables on this theme's own accessibility page are exactly
   * that shape, so this is reachable by the second tab on a real page.
   *
   * Nudging on focusin covers the case the CSS property cannot. */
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

})();

(function () {
  "use strict";

  var toggle = document.getElementById("nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

})();

(function () {
  "use strict";

  var root = document.documentElement;

  var mode = document.getElementById("mode-toggle");
  var state = document.getElementById("mode-state");
  if (!mode || !state) return;

  // The cycle includes "system" deliberately: a two-way switch gives no way
  // back to following the operating system once it has been touched.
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
      try { localStorage.removeItem("theme-mode"); } catch (e) {}
    } else {
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("theme-mode", next); } catch (e) {}
    }
    state.textContent = labels[next];
  }

  state.textContent = labels[current()];
  mode.addEventListener("click", function () {
    apply(order[(order.indexOf(current()) + 1) % order.length]);
  });
})();

/* Reader tools. Each one is opt-in from the page (an attribute the layouts
 * print only when a front-matter key asks for it), so a site that sets none
 * of the keys gets exactly the page it had. None of them is needed to read
 * or copy the documentation: without JavaScript the code is selectable text,
 * the Markdown copy is a plain link and the pager is a pair of links. */
(function () {
  "use strict";

  var live = null;
  function announce(text) {
    if (!live) {
      live = document.createElement("p");
      live.className = "visually-hidden";
      live.setAttribute("aria-live", "polite");
      document.body.appendChild(live);
    }
    live.textContent = "";
    // A fresh text node after a tick is what makes a screen reader repeat
    // the same message on a second copy.
    setTimeout(function () { live.textContent = text; }, 50);
  }

  function flash(btn, label, done) {
    btn.textContent = done;
    announce(done);
    setTimeout(function () { btn.textContent = label; }, 2000);
  }

  function canCopy() {
    return !!(navigator.clipboard && window.isSecureContext);
  }

  /* Copy buttons on code blocks inside [data-copy-code]. The button copies
   * the text a reader would select, so prompts and highlighting spans add
   * nothing to the clipboard. */
  function addCopyButtons() {
    if (!canCopy()) return;
    var scopes = document.querySelectorAll("[data-copy-code]");
    for (var s = 0; s < scopes.length; s++) {
      var blocks = scopes[s].querySelectorAll("pre");
      var label = scopes[s].getAttribute("data-copy-label") || "Copy";
      var done = scopes[s].getAttribute("data-copied-label") || "Copied";
      for (var i = 0; i < blocks.length; i++) wireBlock(blocks[i], label, done);
    }
  }

  function wireBlock(pre, label, done) {
    var code = pre.querySelector("code") || pre;
    var wrap = document.createElement("div");
    wrap.className = "code-wrap";
    pre.parentNode.insertBefore(wrap, pre);
    wrap.appendChild(pre);
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy-btn";
    btn.textContent = label;
    btn.addEventListener("click", function () {
      navigator.clipboard.writeText(code.textContent.replace(/\n$/, "")).then(
        function () { flash(btn, label, done); },
        function () { flash(btn, label, "Copy failed"); }
      );
    });
    wrap.appendChild(btn);
  }

  /* "Copy page as Markdown": the link to the page's Markdown copy gains a
   * button beside it. ClipboardItem with a pending blob keeps the write
   * inside the click, which Safari requires; elsewhere the text is fetched
   * and then written. Same origin, so connect-src self allows it. */
  function addPageCopy() {
    var link = document.querySelector("[data-copy-md]");
    if (!link || !canCopy() || !window.fetch) return;
    var label = link.getAttribute("data-copy-label") || "Copy page";
    var done = link.getAttribute("data-copied-label") || "Copied";
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "tool-btn";
    btn.textContent = label;
    function text() {
      return fetch(link.href, { credentials: "same-origin" }).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        return r.text();
      });
    }
    btn.addEventListener("click", function () {
      var write;
      if (window.ClipboardItem && navigator.clipboard.write) {
        write = navigator.clipboard.write([new ClipboardItem({
          "text/plain": text().then(function (t) { return new Blob([t], { type: "text/plain" }); })
        })]);
      } else {
        write = text().then(function (t) { return navigator.clipboard.writeText(t); });
      }
      write.then(function () { flash(btn, label, done); },
                 function () { flash(btn, label, "Copy failed"); });
    });
    link.parentNode.insertBefore(btn, link);
  }

  /* Arrow keys turn the page, as in mdBook. Only arrows, never a letter:
   * single-character shortcuts would need an off switch (WCAG 2.1.4). The
   * keys are ignored inside anything that takes typing or scrolls sideways,
   * and with any modifier held, so browser and screen-reader keys win. */
  function addPagerKeys() {
    var help = document.querySelector(".kbd-help");
    if (!help) return;
    help.hidden = false;
    document.addEventListener("keydown", function (e) {
      if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
      if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
      var t = e.target;
      if (t && t.closest && t.closest("input, textarea, select, [contenteditable], pre, table, .ssg-table-scroll, #ssg-search-overlay")) return;
      var link = document.querySelector(e.key === "ArrowLeft" ? ".pager-prev" : ".pager-next");
      if (link) { e.preventDefault(); window.location.href = link.href; }
    });
  }

  addCopyButtons();
  addPageCopy();
  addPagerKeys();
})();
