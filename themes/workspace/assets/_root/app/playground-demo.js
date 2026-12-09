// SPDX-License-Identifier: MIT
//
// A small sample app for the playground layout: generate a sample record,
// look up a status code, and summarise the code list. Replace it with your
// own app: the layout loads whatever scripts the page names in
// `app_script_1` to `app_script_5`.
(function () {
  "use strict";

  var CODES = [
    { code: "OK01", name: "Accepted", category: "Success", description: "The record was accepted as sent." },
    { code: "OK02", name: "Accepted with changes", category: "Success", description: "The record was accepted after a field was normalised." },
    { code: "RJ01", name: "Unknown type", category: "Rejected", description: "The record names a type the receiver does not know." },
    { code: "RJ02", name: "Missing field", category: "Rejected", description: "A field the type requires is absent." },
    { code: "RJ03", name: "Bad check digit", category: "Rejected", description: "A reference number fails its Luhn check." },
    { code: "PD01", name: "Pending review", category: "Pending", description: "The record is held for a person to review." }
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
      id: "SAMPLE-" + String(Date.now()).slice(-6),
      currency: CURRENCY[region] || "EUR",
      amount: Number($("#gen-amount").value) || 0,
      created: new Date().toISOString().slice(0, 10)
    };
    $("#gen-out").innerHTML = '<div class="verdict pass">Generated a sample record</div>' +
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
      ? '<div class="tablewrap" tabindex="0" role="region" aria-label="Matching codes"><table><thead><tr><th>Code</th><th>Name</th><th>Category</th><th>Description</th></tr></thead><tbody>' +
        rows.map(codeRow).join("") + "</tbody></table></div>"
      : '<p class="empty">No code matches that query.</p>';
  }

  function renderStats() {
    var counts = {};
    CODES.forEach(function (c) { counts[c.category] = (counts[c.category] || 0) + 1; });
    var html = '<div class="verdict pass">' + CODES.length + " codes in " + Object.keys(counts).length + " categories</div><ul>";
    Object.keys(counts).forEach(function (k) {
      html += "<li>" + esc(k) + ": " + counts[k] + "</li>";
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
  $("#status").textContent = "Ready: running locally in this tab.";
})();
