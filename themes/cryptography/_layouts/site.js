/*
 * SPDX-License-Identifier: Apache-2.0 OR MIT
 */
/* Site behaviour layered on the shared interaction script (main.js):
   the masthead scroll padding, the footer motion toggle, copy buttons
   and the scroll reveals. Every feature is optional: without it the
   page is complete and usable. */
(function () {
  "use strict";

  function ready(callback) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", callback, { once: true });
    } else {
      callback();
    }
  }

  function scrollPadding(root) {
    /* WCAG 2.4.11: the sticky masthead must never cover a focused link. */
    var masthead = document.querySelector(".site-header");
    if (!masthead || !("ResizeObserver" in window)) return;
    new ResizeObserver(function () {
      root.style.scrollPaddingBlockStart = Math.ceil(masthead.getBoundingClientRect().height) + 20 + "px";
    }).observe(masthead);
  }

  function reveal(el) {
    el.classList.add("is-visible");
  }

  function motionToggle(root) {
    /* WCAG 2.3.3: stored on this device only. */
    var motion = document.getElementById("motion-toggle");
    if (!motion) return;
    var off = root.classList.contains("motion-off");
    motion.setAttribute("aria-pressed", String(off));
    motion.addEventListener("click", function () {
      off = !off;
      var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      root.classList.toggle("motion-off", off);
      root.classList.toggle("js-motion", !off && !reduce);
      motion.setAttribute("aria-pressed", String(off));
      if (off) document.querySelectorAll("[data-reveal]").forEach(reveal);
      try {
        if (off) localStorage.setItem("motion", "off");
        else localStorage.removeItem("motion");
      } catch (e) {
        /* Storage unavailable: the choice applies to this page only. */
      }
    });
  }

  function revealOnScroll(root) {
    var items = document.querySelectorAll("[data-reveal]");
    if (!root.classList.contains("js-motion") || !("IntersectionObserver" in window)) {
      items.forEach(reveal);
      return;
    }
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        reveal(entry.target);
        observer.unobserve(entry.target);
      });
    }, { rootMargin: "0px 0px -10% 0px" });
    items.forEach(function (el) { observer.observe(el); });
  }

  function copyButtons() {
    document.querySelectorAll("[data-copy]").forEach(function (button) {
      var source = document.getElementById(button.getAttribute("data-copy"));
      var status = button.parentElement && button.parentElement.querySelector("[data-copy-status]");
      if (!source || !navigator.clipboard) return;
      button.addEventListener("click", function () {
        navigator.clipboard.writeText(source.textContent.trim()).then(function () {
          button.setAttribute("data-copied", "");
          button.textContent = "Copied";
          if (status) status.textContent = "Copied to the clipboard";
          window.setTimeout(function () {
            button.removeAttribute("data-copied");
            button.textContent = "Copy";
          }, 2000);
        });
      });
    });
  }

  ready(function () {
    var root = document.documentElement;
    scrollPadding(root);
    motionToggle(root);
    revealOnScroll(root);
    copyButtons();
  });
})();
