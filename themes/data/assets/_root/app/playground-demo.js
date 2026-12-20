// SPDX-License-Identifier: MIT
//
// A small sample app for the playground layout: generate a sample record,
// look up a status code, and summarise the code list. Replace it with your
// own app: the layout loads whatever scripts the page names in
// `app_script_1` to `app_script_5`.
//
// Every string a visitor meets comes from the data-t-* attributes on
// #pg-strings, which the layout fills from the page's front matter, so the
// same script serves each language. The English below is only a fallback.
(function () {
  "use strict";

  var STRINGS = document.getElementById("pg-strings");
  var LANG = document.documentElement.lang || "en-GB";
  var FALLBACK = {
    ready: "Ready: running locally in this tab.",
    generated: "Generated a sample record",
    idPrefix: "SAMPLE-",
    matching: "Matching codes",
    thCode: "Code", thName: "Name", thCategory: "Category", thDescription: "Description",
    noMatch: "No code matches that query.",
    stats: "%n% codes in %c% categories",
    statItem: "%k%: %v%",
    catSuccess: "Success", catRejected: "Rejected", catPending: "Pending",
    ok01: "Accepted|The record was accepted as sent.",
    ok02: "Accepted with changes|The record was accepted after a field was normalised.",
    rj01: "Unknown type|The record names a type the receiver does not know.",
    rj02: "Missing field|A field the type requires is absent.",
    rj03: "Bad check digit|A reference number fails its Luhn check.",
    pd01: "Pending review|The record is held for a person to review."
  };

  function t(key, vars) {
    var name = "t" + key.charAt(0).toUpperCase() + key.slice(1);
    var s = (STRINGS && STRINGS.dataset[name]) || FALLBACK[key] || "";
    return s.replace(/%(\w+)%/g, function (m, k) {
      return vars && k in vars ? vars[k] : m;
    });
  }

  function num(n) {
    try { return new Intl.NumberFormat(LANG).format(n); } catch (e) { return String(n); }
  }

  function code(id, category) {
    var parts = t(id.toLowerCase()).split("|");
    return { code: id, name: parts[0], category: t(category), description: parts[1] || "" };
  }

  var CODES = [
    code("OK01", "catSuccess"),
    code("OK02", "catSuccess"),
    code("RJ01", "catRejected"),
    code("RJ02", "catRejected"),
    code("RJ03", "catRejected"),
    code("PD01", "catPending")
  ];
  var CURRENCY = { uk: "GBP", eu: "EUR", us: "USD" };

  function $(sel) { return document.querySelector(sel); }
  function $$(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function select(btn) {
    $$(".tablist [role=tab]").forEach(function (b) {
      var on = b === btn;
      b.setAttribute("aria-selected", String(on));
      b.tabIndex = on ? 0 : -1;
    });
    $$(".playground .panel").forEach(function (p) {
      p.setAttribute("data-active", String(p.dataset.panel === btn.dataset.panel));
    });
    if (btn.dataset.panel === "stats") renderStats();
  }

  function onTabKey(e) {
    var tabs = $$(".tablist [role=tab]");
    var i = tabs.indexOf(e.target);
    var next = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
    if (next === undefined) return;
    e.preventDefault();
    var tab = tabs[(next + tabs.length) % tabs.length];
    tab.focus();
    select(tab);
  }

  function generate() {
    var region = $("#gen-preset").value;
    var record = {
      type: $("#gen-type").value,
      id: t("idPrefix") + String(Date.now()).slice(-6),
      currency: CURRENCY[region] || "EUR",
      // A French visitor types 250,00: accept a decimal comma as well.
      amount: Number($("#gen-amount").value.replace(/\s/g, "").replace(",", ".")) || 0,
      created: new Date().toISOString().slice(0, 10)
    };
    $("#gen-out").innerHTML = '<div class="verdict pass">' + esc(t("generated")) + '</div>' +
      '<pre class="code" tabindex="0">' + esc(JSON.stringify(record, null, 2)) + "</pre>";
  }

  function codeRow(c) {
    return '<tr><td class="mono">' + esc(c.code) + "</td><td>" + esc(c.name) + "</td><td>" +
      esc(c.category) + "</td><td>" + esc(c.description) + "</td></tr>";
  }

  function lookup() {
    var q = $("#codes-q").value.trim().toLowerCase();
    var rows = CODES.filter(function (c) {
      return (c.code + " " + c.name + " " + c.description).toLowerCase().indexOf(q) !== -1;
    });
    $("#codes-out").innerHTML = rows.length
      ? '<div class="tablewrap" tabindex="0" role="region" aria-label="' + esc(t("matching")) + '"><table><thead><tr><th>' + esc(t("thCode")) +
        "</th><th>" + esc(t("thName")) + "</th><th>" + esc(t("thCategory")) + "</th><th>" + esc(t("thDescription")) +
        "</th></tr></thead><tbody>" +
        rows.map(codeRow).join("") + "</tbody></table></div>"
      : '<p class="empty">' + esc(t("noMatch")) + "</p>";
  }

  function renderStats() {
    var counts = {};
    CODES.forEach(function (c) { counts[c.category] = (counts[c.category] || 0) + 1; });
    var html = '<div class="verdict pass">' +
      esc(t("stats", { n: num(CODES.length), c: num(Object.keys(counts).length) })) + "</div><ul>";
    Object.keys(counts).forEach(function (k) {
      html += "<li>" + esc(t("statItem", { k: k, v: num(counts[k]) })) + "</li>";
    });
    $("#stats-out").innerHTML = html + "</ul>";
  }

  $$(".tablist [role=tab]").forEach(function (b) {
    b.tabIndex = b.getAttribute("aria-selected") === "true" ? 0 : -1;
    b.addEventListener("click", function () { select(b); });
    b.addEventListener("keydown", onTabKey);
  });
  $("#gen-go").addEventListener("click", generate);
  $("#codes-go").addEventListener("click", lookup);
  $("#codes-q").addEventListener("keydown", function (e) { if (e.key === "Enter") lookup(); });
  $("#status").textContent = t("ready");
})();
