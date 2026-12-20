// SPDX-License-Identifier: MIT
//
// A small sample app for the workspace layout, so the theme runs out of the
// box. It answers three kinds of input: a JSON record (checked against a few
// rules), a record type name (looked up in a tiny catalogue) and a number
// with a Luhn check digit. Replace it with your own app: the layout loads
// whatever scripts the page names in `app_script_1` to `app_script_5`.
(function () {
  "use strict";

  var CATALOGUE = {
    "order.v2": { name: "Order", fields: ["id", "customer", "lines", "total"], note: "A customer order with its lines." },
    "invoice.v1": { name: "Invoice", fields: ["id", "order", "amount", "due"], note: "An invoice raised against an order." },
    "customer.v3": { name: "Customer", fields: ["id", "name", "email"], note: "A customer and how to reach them." }
  };
  var lastResult = null;

  function $(sel) { return document.querySelector(sel); }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  }

  function luhn(digits) {
    var sum = 0;
    for (var i = 0; i < digits.length; i++) {
      var d = Number(digits.charAt(digits.length - 1 - i));
      if (i % 2 === 1) d = d * 2 > 9 ? d * 2 - 9 : d * 2;
      sum += d;
    }
    return sum % 10 === 0;
  }

  function classify(input) {
    var s = input.trim();
    if (!s) return { kind: "empty" };
    if (s.charAt(0) === "{") return { kind: "record", text: s };
    if (/^[a-z]+\.v\d+$/i.test(s)) return { kind: "type", id: s.toLowerCase() };
    if (/^\d[\d ]{7,22}$/.test(s)) return { kind: "number", value: s.replace(/ /g, "") };
    return { kind: "search", query: s.toLowerCase() };
  }

  function describe(intent) {
    return {
      record: "Read as a JSON record: checking it against its type's rules.",
      type: "Read as a record type: looking it up.",
      number: "Read as a reference number: checking its Luhn check digit.",
      search: "Searching the record types."
    }[intent.kind] || "";
  }

  function recordFindings(doc) {
    var type = CATALOGUE[doc.type];
    if (!type) {
      return [{ rule: "TYPE-001", message: "The record names no known type.", path: "$.type", fix: "Set type to one of " + Object.keys(CATALOGUE).join(", ") + "." }];
    }
    return type.fields.filter(function (f) { return !(f in doc); }).map(function (f) {
      return { rule: "FIELD-001", message: "A required field is missing.", path: "$." + f, fix: "Add " + f + " to the record." };
    });
  }

  function findingList(items) {
    var list = el("ul", "ws-findings");
    items.forEach(function (f) {
      var li = el("li");
      li.appendChild(el("span", "ws-rule", f.rule));
      li.appendChild(el("span", "ws-msg", f.message));
      li.appendChild(el("code", "ws-path", f.path));
      li.appendChild(el("span", "ws-fix", f.fix));
      list.appendChild(li);
    });
    return list;
  }

  function answer(nodes) {
    var out = $("#ws-answer");
    out.innerHTML = "";
    nodes.forEach(function (n) { out.appendChild(n); });
  }

  function verdict(ok, text) {
    return el("div", "ws-verdict " + (ok ? "is-pass" : "is-fail"), text);
  }

  function handleRecord(intent) {
    var doc;
    try {
      doc = JSON.parse(intent.text);
    } catch (e) {
      lastResult = null;
      return answer([verdict(false, "This is not valid JSON: " + e.message)]);
    }
    var findings = recordFindings(doc);
    lastResult = { kind: "record", findings: findings };
    answer([
      verdict(!findings.length, findings.length ? findings.length + " finding(s)" : "The record passes every rule for its type."),
      findings.length ? findingList(findings) : el("p", "ws-note", "Checked: the type is known and every required field is present.")
    ]);
  }

  function handleType(intent) {
    var t = CATALOGUE[intent.id];
    if (!t) {
      lastResult = null;
      return answer([verdict(false, "No record type is called " + intent.id + ".")]);
    }
    lastResult = { kind: "type", info: { id: intent.id, name: t.name, fields: t.fields } };
    answer([verdict(true, t.name + " (" + intent.id + ")"), el("p", "ws-note", t.note + " Required fields: " + t.fields.join(", ") + ".")]);
  }

  function handleNumber(intent) {
    var ok = luhn(intent.value);
    lastResult = null;
    answer([verdict(ok, ok ? "The check digit is correct." : "The check digit is wrong: the number was mistyped.")]);
  }

  function handleSearch(intent) {
    var hits = Object.keys(CATALOGUE).filter(function (id) {
      return id.indexOf(intent.query) !== -1 || CATALOGUE[id].name.toLowerCase().indexOf(intent.query) !== -1;
    });
    lastResult = null;
    answer([hits.length ? el("p", "ws-note", "Record types: " + hits.join(", ") + ".") : el("p", "ws-note", "Nothing matches. Try order, invoice or customer.")]);
  }

  function renderSources(intent) {
    var box = $("#ws-sources");
    box.innerHTML = "";
    var item = el("div", "ws-source");
    item.appendChild(el("span", "ws-source-kind", "Rules"));
    item.appendChild(el("span", "ws-source-name", Object.keys(CATALOGUE).length + " record types"));
    item.appendChild(el("span", "ws-source-note", "Built into this page. Nothing is uploaded."));
    box.appendChild(item);
    if (intent && intent.text) {
      var doc = el("div", "ws-source");
      doc.appendChild(el("span", "ws-source-kind", "Your input"));
      doc.appendChild(el("span", "ws-source-name", intent.text.length + " characters, in this tab only"));
      box.appendChild(doc);
    }
  }

  function offerCard(label, name, body) {
    var card = el("div", "ws-offer");
    card.appendChild(el("span", "ws-offer-label", label));
    card.appendChild(el("span", "ws-offer-note", "JSON"));
    var row = el("div", "ws-offer-actions");
    var dl = el("a", "ws-chip", "Download");
    dl.href = URL.createObjectURL(new Blob([body], { type: "application/json" }));
    dl.download = name;
    row.appendChild(dl);
    card.appendChild(row);
    return card;
  }

  function renderStudio() {
    var box = $("#ws-studio");
    box.innerHTML = "";
    if (!lastResult) {
      box.appendChild(el("p", "ws-note", "Run something and the outputs appear here."));
    } else if (lastResult.kind === "record") {
      box.appendChild(offerCard("Findings as JSON", "findings.json", JSON.stringify(lastResult.findings, null, 2)));
    } else {
      box.appendChild(offerCard("Record type", lastResult.info.id + ".json", JSON.stringify(lastResult.info, null, 2)));
    }
  }

  var HANDLERS = { record: handleRecord, type: handleType, number: handleNumber, search: handleSearch };

  function submit() {
    var intent = classify($("#ws-input").value);
    $("#ws-intent").textContent = describe(intent);
    if (intent.kind === "empty") {
      answer([el("p", "ws-note", "Paste a JSON record, or type a record type such as order.v2.")]);
      return;
    }
    HANDLERS[intent.kind](intent);
    renderSources(intent);
    renderStudio();
  }

  function init() {
    var input = $("#ws-input");
    if (!input) return;
    $("#ws-go").addEventListener("click", submit);
    input.addEventListener("keydown", function (e) {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        submit();
      }
    });
    input.addEventListener("input", function () {
      $("#ws-intent").textContent = describe(classify(input.value));
    });
    document.querySelectorAll("[data-ws-example]").forEach(function (b) {
      b.addEventListener("click", function () {
        input.value = b.getAttribute("data-ws-example");
        submit();
      });
    });
    var status = $("#ws-status");
    status.textContent = "Ready: running locally in this tab.";
    status.className = "ws-status is-ready";
    renderSources(null);
    renderStudio();
  }

  init();
})();
