/*!
 * SPDX-License-Identifier: MIT
 */
/* Consulting — site interactions */
(function () {
  "use strict";

  document.querySelectorAll("#year").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  // Move SSG search button into header slot when needed
  var searchSlot = document.querySelector("[data-ssg-search]");
  var searchButton = document.getElementById("ssg-search-btn");
  if (searchSlot && searchButton) {
    searchSlot.replaceWith(searchButton);
  }

  // Print: expand disclosures for print and restore afterwards
  var printOpenedDetails = [];
  var openDetailsForPrint = function () {
    printOpenedDetails = [];
    document.querySelectorAll("details").forEach(function (details) {
      if (!details.open) {
        printOpenedDetails.push(details);
        details.open = true;
        details.setAttribute("data-print-opened", "true");
      }
    });
  };
  var restoreDetailsAfterPrint = function () {
    printOpenedDetails.forEach(function (details) {
      details.open = false;
      details.removeAttribute("data-print-opened");
    });
    printOpenedDetails = [];
  };
  if ("onbeforeprint" in window) {
    window.addEventListener("beforeprint", function () {
      openDetailsForPrint();
      trackEvent("article_print_start", { url: canonicalUrl() });
    });
    window.addEventListener("afterprint", restoreDetailsAfterPrint);
  }
  if (window.matchMedia) {
    var printMedia = window.matchMedia("print");
    var onPrintMediaChange = function (event) {
      if (event.matches) openDetailsForPrint();
      else restoreDetailsAfterPrint();
    };
    if (printMedia.addEventListener) printMedia.addEventListener("change", onPrintMediaChange);
    else if (printMedia.addListener) printMedia.addListener(onPrintMediaChange);
  }

  var hLang = (document.documentElement.getAttribute("lang") || "en").slice(0, 2).toLowerCase();
  var L = hLang === "fr" ? {
    openNav: "Ouvrir la navigation",
    closeNav: "Fermer la navigation"
  } : hLang === "de" ? {
    openNav: "Navigation öffnen",
    closeNav: "Navigation schließen"
  } : {
    openNav: "Open navigation",
    closeNav: "Close navigation"
  };

  var trackEvent = function (name, data) {
    var payload = {
      event: name,
      path: window.location.pathname,
      title: document.title,
      ts: new Date().toISOString()
    };
    Object.keys(data || {}).forEach(function (key) { payload[key] = data[key]; });
    window.dispatchEvent(new CustomEvent("site:analytics", { detail: payload }));
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push(payload);
    var analyticsEndpoint = (document.body && document.body.getAttribute("data-analytics")) || "";
    if (analyticsEndpoint && navigator.sendBeacon) {
      navigator.sendBeacon(analyticsEndpoint, JSON.stringify(payload));
    }
  };

  var canonicalUrl = function () {
    var canonical = document.querySelector('link[rel="canonical"]');
    return canonical ? canonical.getAttribute("href") : window.location.href;
  };

  var buildArticleToc = function () {
    var article = document.querySelector('article[role="article"]');
    var hero = article && article.querySelector(".essay-hero");
    var body = article && article.querySelector(".essay-body .container");
    if (!article || !hero || !body || article.querySelector(".article-toc")) return;
    var headings = Array.prototype.slice.call(body.querySelectorAll(".report-nav h2, .programme-map h2, .essay-chapter > h2"));
    if (headings.length < 4) return;
    var tocLabels = hLang === "fr" ? { title: "Dans cet article", jump: "Aller à " }
      : hLang === "de" ? { title: "In diesem Artikel", jump: "Springen zu " }
      : { title: "In this article", jump: "Jump to " };
    var nav = document.createElement("nav");
    nav.className = "article-toc";
    nav.setAttribute("aria-label", tocLabels.title);
    var inner = document.createElement("div");
    inner.className = "container article-toc-inner";
    var heading = document.createElement("p");
    heading.className = "article-toc-label";
    heading.textContent = tocLabels.title;
    var list = document.createElement("ol");
    list.className = "article-toc-list";
    headings.forEach(function (headingEl, index) {
      var parentId = headingEl.closest("[id]");
      var targetId = headingEl.id || (parentId && parentId.id) || "section-" + (index + 1);
      if (!headingEl.id && (!parentId || !parentId.id)) headingEl.id = targetId;
      var text = headingEl.textContent.trim().replace(/\s+/g, " ");
      var item = document.createElement("li");
      var link = document.createElement("a");
      link.href = "#" + encodeURIComponent(targetId);
      link.textContent = text;
      link.addEventListener("click", function () {
        trackEvent("article_toc_click", { target: targetId, label: text });
      });
      item.appendChild(link);
      list.appendChild(item);
    });
    inner.appendChild(heading);
    inner.appendChild(list);
    nav.appendChild(inner);
    hero.insertAdjacentElement("afterend", nav);
  };
  buildArticleToc();

  // Current-page indicators for primary navigation and footer links
  var currentPath = window.location.pathname.replace(/\/index\.html$/, "/");
  document.querySelectorAll(".nav-link, .site-footer a").forEach(function (link) {
    var href = link.getAttribute("href");
    if (!href || href.startsWith("http") || href.startsWith("mailto:") || href.startsWith("#")) return;
    var linkPath;
    try {
      linkPath = new URL(href, window.location.href).pathname.replace(/\/index\.html$/, "/");
    } catch (e) {
      return;
    }
    var exact = linkPath === currentPath;
    var section = linkPath !== "/" && currentPath.startsWith(linkPath) && /\/(notes|notizen)\//.test(linkPath);
    if (exact || section) {
      link.classList.add("active");
      link.setAttribute("aria-current", exact ? "page" : "location");
    }
  });

  // Mobile navigation disclosure
  var nav = document.querySelector(".site-nav");
  var navToggle = document.getElementById("navToggle");
  if (nav && navToggle) {
    var closeNav = function () {
      nav.classList.remove("open");
      navToggle.setAttribute("aria-expanded", "false");
    };
    navToggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
      var labelSpan = navToggle.querySelector(".visually-hidden");
      if (labelSpan) labelSpan.textContent = open ? L.closeNav : L.openNav;
    });
    nav.querySelectorAll(".nav-link").forEach(function (link) {
      link.addEventListener("click", closeNav);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        closeNav();
        navToggle.focus();
      }
    });
  }

  // Sticky header shadow on scroll
  var header = document.querySelector(".site-header");
  if (header) {
    var onScroll = function () {
      if (window.scrollY > 4) header.classList.add("scrolled");
      else header.classList.remove("scrolled");
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  // Three-state theme mode control (System -> Light -> Dark -> System)
  var rootEl = document.documentElement;
  var modeBtn = document.getElementById("mode-toggle");
  var modeState = document.getElementById("mode-state");
  if (modeBtn && modeState) {
    var modeOrder = ["system", "light", "dark"];
    var modeLabels = {
      system: modeState.getAttribute("data-label-system") || modeState.textContent.trim() || "System",
      light: modeBtn.getAttribute("data-label-light") || "Light",
      dark: modeBtn.getAttribute("data-label-dark") || "Dark"
    };
    var currentMode = function () {
      var attr = rootEl.getAttribute("data-theme");
      return attr === "light" || attr === "dark" ? attr : "system";
    };
    var applyMode = function (next) {
      if (next === "system") {
        rootEl.removeAttribute("data-theme");
        try { localStorage.removeItem("theme"); } catch (e) { /* no-op */ }
      } else {
        rootEl.setAttribute("data-theme", next);
        try { localStorage.setItem("theme", next); } catch (e) { /* no-op */ }
      }
      modeState.textContent = modeLabels[next];
      document.dispatchEvent(new CustomEvent("themechange", { detail: { theme: next } }));
    };
    modeState.textContent = modeLabels[currentMode()];
    modeBtn.addEventListener("click", function () {
      var idx = modeOrder.indexOf(currentMode());
      applyMode(modeOrder[(idx + 1) % modeOrder.length]);
    });
  }

  // Contact intake form — progressive POST fetch with mailto fallback & email reveal
  var form = document.getElementById("intakeForm");
  if (form) {
    var statusEl = document.getElementById("intakeStatus");
    var revealBtn = document.getElementById("emailReveal");
    var revealedEl = document.getElementById("emailRevealed");

    var fT = hLang === "fr" ? {
      sending: "Envoi en cours…",
      opening: "Ouverture de votre messagerie avec un brouillon prérempli…",
      required: "Merci de compléter les champs obligatoires en surbrillance.",
      invalidEmail: "Merci de saisir une adresse e-mail correcte.",
      failPrefix: "L’envoi a échoué (HTTP ",
      retry: " Veuillez réessayer plus tard.",
      network: "Erreur réseau. Veuillez réessayer plus tard.",
      mailFail: "Impossible de composer l’e-mail. Veuillez réessayer le formulaire."
    } : hLang === "de" ? {
      sending: "Wird gesendet…",
      opening: "Ihr E-Mail-Programm wird mit einem vorausgefüllten Entwurf geöffnet…",
      required: "Bitte füllen Sie die hervorgehobenen Pflichtfelder aus.",
      invalidEmail: "Bitte geben Sie eine gültige E-Mail-Adresse ein.",
      failPrefix: "Senden fehlgeschlagen (HTTP ",
      retry: " Bitte versuchen Sie es später erneut.",
      network: "Netzwerkfehler. Bitte versuchen Sie es später erneut.",
      mailFail: "E-Mail kann nicht erstellt werden. Bitte das Formular erneut versuchen."
    } : {
      sending: "Sending…",
      opening: "Opening your email client with a pre-filled draft…",
      required: "Please complete the highlighted required fields.",
      invalidEmail: "Please enter a valid email address.",
      failPrefix: "Submission failed (HTTP ",
      retry: " Please try again shortly.",
      network: "Network error. Please try again shortly.",
      mailFail: "Unable to compose email. Please try the form again."
    };

    var decodeAddr = function (b64) {
      try { return atob(b64 || ""); } catch (e) { return ""; }
    };

    var parseSafeEmail = function (b64) {
      var raw = decodeAddr(b64).trim();
      var parts = raw.split("@");
      if (parts.length !== 2) return null;
      var local = parts[0];
      var domain = parts[1];
      if (!/^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+$/.test(local)) return null;
      if (!/^[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$/.test(domain)) return null;
      var domainLabels = domain.split(".").map(function (seg) {
        return encodeURIComponent(seg);
      });
      return {
        display: local + "@" + domain,
        href: "mailto:" + encodeURIComponent(local) + "@" + domainLabels.join(".")
      };
    };

    if (revealBtn && revealedEl) {
      revealBtn.addEventListener("click", function () {
        var mail = parseSafeEmail(form.getAttribute("data-mailto"));
        if (!mail) return;
        revealedEl.href = mail.href;
        revealedEl.textContent = mail.display;
        revealedEl.hidden = false;
        revealBtn.hidden = true;
      });
    }

    var setStatus = function (msg, state) {
      if (!statusEl) return;
      statusEl.textContent = msg;
      if (state) statusEl.setAttribute("data-state", state);
      else statusEl.removeAttribute("data-state");
      statusEl.hidden = !msg;
    };

    var validate = function () {
      var firstInvalid = null;
      var emailInvalid = false;
      Array.prototype.forEach.call(form.querySelectorAll("[required]"), function (el) {
        var val = (el.value || "").trim();
        var ok = val.length > 0;
        if (ok && el.type === "email") {
          ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val);
          if (!ok) emailInvalid = true;
        }
        if (!ok) {
          el.setAttribute("aria-invalid", "true");
          if (!firstInvalid) firstInvalid = el;
        } else {
          el.removeAttribute("aria-invalid");
        }
      });
      if (firstInvalid) {
        setStatus(emailInvalid && firstInvalid.type === "email" ? fT.invalidEmail : fT.required, "error");
        firstInvalid.focus();
        return false;
      }
      setStatus("");
      return true;
    };

    form.addEventListener("input", function (e) {
      if (e.target && e.target.getAttribute("aria-invalid") === "true") {
        if ((e.target.value || "").trim().length > 0) e.target.removeAttribute("aria-invalid");
      }
    });

    var sanitizeSameOriginPath = function (raw, fallback) {
      var candidate = (raw || "").trim();
      if (!candidate) return fallback;
      try {
        var parsed = new URL(candidate, window.location.origin);
        if (parsed.origin !== window.location.origin) return fallback;
        var segments = parsed.pathname.split("/").map(function (seg) {
          return encodeURIComponent(decodeURIComponent(seg));
        });
        return segments.join("/") + (parsed.hash ? "#" + encodeURIComponent(parsed.hash.slice(1)) : "");
      } catch (e) {
        return fallback;
      }
    };

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var gotcha = form.querySelector('input[name="_gotcha"]');
      if (gotcha && gotcha.value) return;
      if (!validate()) return;

      var endpoint = (form.getAttribute("action") || "").trim();
      var redirect = sanitizeSameOriginPath(form.getAttribute("data-redirect"), "/thanks/");
      var useEndpoint = endpoint && /^https?:\/\//.test(endpoint) && endpoint.indexOf("YOUR_FORM_ID") === -1;

      if (useEndpoint) {
        var submitBtn = form.querySelector('button[type="submit"]');
        if (submitBtn) submitBtn.disabled = true;
        setStatus(fT.sending);
        var fd = new FormData(form);
        fetch(endpoint, {
          method: "POST",
          body: fd,
          headers: { Accept: "application/json" }
        }).then(function (r) {
          if (r.ok) {
            window.location.assign(redirect);
            return null;
          }
          return r.json().catch(function () { return {}; }).then(function (body) {
            var detail = (body && body.errors && body.errors[0] && body.errors[0].message) || "";
            setStatus(fT.failPrefix + r.status + ")." + (detail ? " " + detail : fT.retry), "error");
            if (submitBtn) submitBtn.disabled = false;
          });
        }).catch(function () {
          setStatus(fT.network, "error");
          if (submitBtn) submitBtn.disabled = false;
        });
        return;
      }

      var data = {};
      Array.prototype.forEach.call(form.elements, function (el) {
        if (!el.name || el.name.charAt(0) === "_") return;
        data[el.name] = (el.value || "").trim();
      });
      var host = (window.location && window.location.hostname) ? window.location.hostname : "website";
      var subject = "[" + (data.purpose || "Enquiry") + "] " + (data.name || "Website enquiry");
      var body = [
        "Name: " + (data.name || ""),
        "Organisation: " + (data.organisation || "—"),
        "Email: " + (data.email || ""),
        "Purpose: " + (data.purpose || ""),
        "Timeline: " + (data.timeline || "—"),
        "",
        data.message || "",
        "",
        "—",
        "Submitted from " + host
      ].join("\n");
      var toMail = parseSafeEmail(form.getAttribute("data-mailto"));
      if (!toMail) { setStatus(fT.mailFail, "error"); return; }
      setStatus(fT.opening);
      window.location.assign(toMail.href + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body));
    });
  }

  // Article sharing, copy-link, and static PDF download toolbar
  var buildSafePdfPath = function (raw) {
    var candidate = (raw || "").trim();
    if (!candidate) return "";
    try {
      var parsed = new URL(candidate, window.location.origin);
      if (parsed.origin !== window.location.origin || !/\.pdf$/i.test(parsed.pathname)) return "";
      var segments = parsed.pathname.split("/").map(function (seg) {
        return encodeURIComponent(decodeURIComponent(seg));
      });
      return {
        href: segments.join("/"),
        filename: segments[segments.length - 1] || "article.pdf"
      };
    } catch (e) {
      return "";
    }
  };
  var articleEl = document.querySelector('article[role="article"]');
  var articleHero = document.querySelector(".essay-hero");
  var articleMeta = articleHero && articleHero.querySelector(".essay-meta");
  if (articleHero && articleMeta && !articleHero.querySelector(".article-actions")) {
    var shareUrl = canonicalUrl();
    var pdfInfo = buildSafePdfPath(articleEl && articleEl.getAttribute("data-pdf-href"));
    var titleEl = articleHero.querySelector(".essay-title");
    var shareTitle = titleEl ? titleEl.textContent.trim() : document.title;
    var encodedUrl = encodeURIComponent(shareUrl);
    var encodedTitle = encodeURIComponent(shareTitle);
    var actions = document.createElement("div");
    actions.className = "article-actions";
    var actionLabels = hLang === "fr" ? {
      group: "Partager, enregistrer ou imprimer l’article",
      visible: "Partager ou imprimer l’article",
      sharePrefix: "Partager sur ",
      copy: "Copier le lien de l’article",
      copied: "Lien de l’article copié",
      prompt: "Copier le lien de l’article",
      print: "Télécharger le PDF"
    } : hLang === "de" ? {
      group: "Artikel teilen, speichern oder drucken",
      visible: "Artikel teilen oder drucken",
      sharePrefix: "Teilen auf ",
      copy: "Artikellink kopieren",
      copied: "Artikellink kopiert",
      prompt: "Artikellink kopieren",
      print: "PDF herunterladen"
    } : {
      group: "Share, save or print article",
      visible: "Share or print article",
      sharePrefix: "Share on ",
      copy: "Copy article link",
      copied: "Article link copied",
      prompt: "Copy article link",
      print: "Download PDF"
    };
    actions.setAttribute("role", "group");
    actions.setAttribute("aria-label", actionLabels.group);

    var icons = {
      shareNet: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5.001 2.5 2.5 0 0 1 0-5ZM3 9h4v12H3V9Zm7 0h3.83v1.64h.05c.53-1 1.84-2.06 3.79-2.06 4.05 0 4.8 2.67 4.8 6.14V21h-4v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.13 1.45-2.13 2.94V21h-4V9Z"/></svg>',
      x: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.86 10.47 21.15 2h-1.73l-6.33 7.36L8.03 2H2.2l7.64 11.12L2.2 22h1.73l6.68-7.77L15.95 22h5.83l-7.92-11.53Zm-2.36 2.75-.77-1.1L4.57 3.3H7.2l4.98 7.13.77 1.1 6.47 9.27h-2.63l-5.29-7.58Z"/></svg>',
      facebook: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M14 8.7V6.9c0-.86.2-1.3 1.4-1.3H17V2.2c-.78-.08-1.56-.13-2.35-.14-3.48 0-4.65 2.12-4.65 4.52V8.7H7v3.8h3V22h4v-9.5h2.75l.45-3.8H14Z"/></svg>',
      email: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M4 6h16v12H4z"/><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="m4 7 8 6 8-6"/></svg>',
      copy: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M10 13a5 5 0 0 0 7.07 0l2.12-2.12a5 5 0 0 0-7.07-7.07L10.9 5.03"/><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M14 11a5 5 0 0 0-7.07 0L4.81 13.12a5 5 0 0 0 7.07 7.07l1.22-1.22"/></svg>',
      pdf: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" d="M7 2.75h6.2L18 7.55v13.7H7z"/><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" d="M13 2.75V8h5"/><path fill="currentColor" d="M8.75 15.75h.85c.8 0 1.35-.48 1.35-1.2 0-.74-.53-1.17-1.36-1.17H7.9v4.5h.85v-2.13Zm0-.72v-.93h.72c.4 0 .62.17.62.46 0 .3-.23.47-.62.47h-.72Zm3.05 2.85h1.53c1.4 0 2.28-.88 2.28-2.25s-.88-2.25-2.28-2.25H11.8v4.5Zm.86-.75v-3h.62c.88 0 1.43.56 1.43 1.5s-.55 1.5-1.43 1.5h-.62Zm3.75.75h.86v-1.76h1.68v-.74h-1.68v-1.25h1.88v-.75h-2.74v4.5Z"/></svg>'
    };
    var links = [
      ["LinkedIn", "https://www.linkedin.com/sharing/share-offsite/?url=" + encodedUrl, icons.shareNet],
      ["X", "https://twitter.com/intent/tweet?url=" + encodedUrl + "&text=" + encodedTitle, icons.x],
      ["Facebook", "https://www.facebook.com/sharer/sharer.php?u=" + encodedUrl, icons.facebook],
      ["Email", "mailto:?subject=" + encodedTitle + "&body=" + encodedUrl, icons.email]
    ];
    var label = document.createElement("span");
    label.className = "article-actions-label";
    label.textContent = actionLabels.visible;
    actions.appendChild(label);
    links.forEach(function (item) {
      var anchor = document.createElement("a");
      anchor.className = "article-share-link";
      anchor.href = item[1];
      if (item[0] !== "Email") {
        anchor.target = "_blank";
        anchor.rel = "noopener noreferrer";
      }
      anchor.setAttribute("aria-label", actionLabels.sharePrefix + item[0]);
      anchor.innerHTML = item[2];
      anchor.addEventListener("click", function () {
        trackEvent("article_share_click", { channel: item[0], url: shareUrl });
      });
      actions.appendChild(anchor);
    });
    var copyButton = document.createElement("button");
    copyButton.className = "article-copy-link";
    copyButton.type = "button";
    copyButton.setAttribute("aria-label", actionLabels.copy);
    copyButton.innerHTML = icons.copy;
    copyButton.addEventListener("click", function () {
      var done = function () {
        trackEvent("article_copy_link", { url: shareUrl });
        copyButton.setAttribute("aria-label", actionLabels.copied);
        setTimeout(function () { copyButton.setAttribute("aria-label", actionLabels.copy); }, 1800);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(shareUrl).then(done).catch(function () {
          window.prompt(actionLabels.prompt, shareUrl);
        });
      } else {
        window.prompt(actionLabels.prompt, shareUrl);
      }
    });
    actions.appendChild(copyButton);
    if (pdfInfo) {
      var pdfLink = document.createElement("a");
      pdfLink.className = "article-pdf-link";
      pdfLink.href = pdfInfo.href;
      pdfLink.download = pdfInfo.filename;
      pdfLink.setAttribute("aria-label", actionLabels.print + ": " + shareTitle);
      pdfLink.setAttribute("title", actionLabels.print);
      pdfLink.innerHTML = icons.pdf;
      pdfLink.addEventListener("click", function (event) {
        trackEvent("article_pdf_download", { url: shareUrl, pdf: pdfInfo.href });
        if (event.altKey) {
          event.preventDefault();
          openDetailsForPrint();
          window.print();
        }
      });
      actions.appendChild(pdfLink);
    }
    articleMeta.insertAdjacentElement("afterend", actions);
  }

  // Populate Apple Style Guide running print footer title via same-origin CSSOM
  (function () {
    var headingEl = document.querySelector(".essay-title, h1");
    var authorEl = document.querySelector('meta[name="author"]');
    var headingText = headingEl ? (headingEl.textContent || "").replace(/\s+/g, " ").trim() : "";
    var authorText = authorEl ? (authorEl.getAttribute("content") || "").trim() : "";
    var combined = authorText && headingText ? authorText + " \u00b7 " + headingText : (headingText || authorText);
    var safeFooter = combined.replace(/["\\\r\n{}<>]/g, "").trim();
    if (!safeFooter || !document.styleSheets) return;
    if (safeFooter.length > 76) safeFooter = safeFooter.slice(0, 75).trimEnd() + "\u2026";
    for (var i = 0; i < document.styleSheets.length; i += 1) {
      try {
        var sheet = document.styleSheets[i];
        if (sheet && sheet.cssRules) {
          sheet.insertRule(':root { --print-footer-title: "' + safeFooter + '"; }', sheet.cssRules.length);
          break;
        }
      } catch (e) { /* skip cross-origin or locked stylesheet */ }
    }
  })();

  // Gentle scroll reveal where motion is permitted
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!reduceMotion && "IntersectionObserver" in window) {
    var targets = document.querySelectorAll(
      ".card, .note, .agent-card, .timeline > li, .project-detail-inner, .feature-grid > *, .studio-split > *, .audience-item, .offer, .proof-tile, .step, .scope-col"
    );
    targets.forEach(function (el) { el.classList.add("reveal"); });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });
    targets.forEach(function (el) { io.observe(el); });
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
