// SPDX-License-Identifier: MIT
//
// A small sample app for the workspace layout, so the theme runs out of the
// box. It answers three kinds of input: a JSON record (checked against a few
// rules), a record type name (looked up in a tiny catalogue) and a number
// with a Luhn check digit. Replace it with your own app: the layout loads
// whatever scripts the page names in `app_script_1` to `app_script_5`.
//
// Every string a visitor meets comes from the data-t-* attributes on
// #ws-strings, which the layout fills from the page's front matter, so the
// same script serves each language. The English below is only a fallback.
(function () {
  "use strict";

  var STRINGS = document.getElementById("ws-strings");
  var LANG = document.documentElement.lang || "en-GB";
  var FALLBACK = {
    ready: "Ready: running locally in this tab.",
    intentRecord: "Read as a JSON record: checking it against its type's rules.",
    intentType: "Read as a record type: looking it up.",
    intentNumber: "Read as a reference number: checking its Luhn check digit.",
    intentSearch: "Searching the record types.",
    typeUnknown: "The record names no known type.",
    typeFix: "Set type to one of %list%.",
    fieldMissing: "A required field is missing.",
    fieldFix: "Add %field% to the record.",
    badJson: "This is not valid JSON: %error%",
    findingsOne: "%n% finding",
    findingsOther: "%n% findings",
    pass: "The record passes every rule for its type.",
    passNote: "Checked: the type is known and every required field is present.",
    noType: "No record type is called %id%.",
    required: " Required fields: %list%.",
    luhnOk: "The check digit is correct.",
    luhnBad: "The check digit is wrong: the number was mistyped.",
    typesFound: "Record types: %list%.",
    noHits: "Nothing matches. Try order, invoice or customer.",
    srcRules: "Rules",
    srcTypes: "%n% record types",
    srcRulesNote: "Built into this page. Nothing is uploaded.",
    srcInput: "Your input",
    srcInputNote: "%n% characters, in this tab only",
    download: "Download",
    studioEmpty: "Run something and the outputs appear here.",
    studioFindings: "Findings as JSON",
    studioFindingsFile: "findings.json",
    studioType: "Record type",
    empty: "Paste a JSON record, or type a record type such as order.v2.",
    orderName: "Order", orderNote: "A customer order with its lines.",
    invoiceName: "Invoice", invoiceNote: "An invoice raised against an order.",
    customerName: "Customer", customerNote: "A customer and how to reach them."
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

  function list(items) {
    try { return new Intl.ListFormat(LANG, { type: "conjunction" }).format(items); } catch (e) { return items.join(", "); }
  }

  function plural(n) {
    var form = "other";
    try { form = new Intl.PluralRules(LANG).select(n); } catch (e) { form = n === 1 ? "one" : "other"; }
    return t(form === "one" ? "findingsOne" : "findingsOther", { n: num(n) });
  }

  var CATALOGUE = {
    "order.v2": { name: t("orderName"), fields: ["id", "customer", "lines", "total"], note: t("orderNote") },
    "invoice.v1": { name: t("invoiceName"), fields: ["id", "order", "amount", "due"], note: t("invoiceNote") },
    "customer.v3": { name: t("customerName"), fields: ["id", "name", "email"], note: t("customerNote") }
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
    var key = { record: "intentRecord", type: "intentType", number: "intentNumber", search: "intentSearch" }[intent.kind];
    return key ? t(key) : "";
  }

  function recordFindings(doc) {
    var type = CATALOGUE[doc.type];
    if (!type) {
      return [{ rule: "TYPE-001", message: t("typeUnknown"), path: "$.type", fix: t("typeFix", { list: Object.keys(CATALOGUE).join(", ") }) }];
    }
    return type.fields.filter(function (f) { return !(f in doc); }).map(function (f) {
      return { rule: "FIELD-001", message: t("fieldMissing"), path: "$." + f, fix: t("fieldFix", { field: f }) };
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
      return answer([verdict(false, t("badJson", { error: e.message }))]);
    }
    var findings = recordFindings(doc);
    lastResult = { kind: "record", findings: findings };
    answer([
      verdict(!findings.length, findings.length ? plural(findings.length) : t("pass")),
      findings.length ? findingList(findings) : el("p", "ws-note", t("passNote"))
    ]);
  }

  function handleType(intent) {
    var type = CATALOGUE[intent.id];
    if (!type) {
      lastResult = null;
      return answer([verdict(false, t("noType", { id: intent.id }))]);
    }
    lastResult = { kind: "type", info: { id: intent.id, name: type.name, fields: type.fields } };
    answer([verdict(true, type.name + " (" + intent.id + ")"), el("p", "ws-note", type.note + t("required", { list: list(type.fields) }))]);
  }

  function handleNumber(intent) {
    var ok = luhn(intent.value);
    lastResult = null;
    answer([verdict(ok, ok ? t("luhnOk") : t("luhnBad"))]);
  }

  function handleSearch(intent) {
    var hits = Object.keys(CATALOGUE).filter(function (id) {
      return id.indexOf(intent.query) !== -1 || CATALOGUE[id].name.toLowerCase().indexOf(intent.query) !== -1;
    });
    lastResult = null;
    answer([hits.length ? el("p", "ws-note", t("typesFound", { list: list(hits) })) : el("p", "ws-note", t("noHits"))]);
  }

  function renderSources(intent) {
    var box = $("#ws-sources");
    box.innerHTML = "";
    var item = el("div", "ws-source");
    item.appendChild(el("span", "ws-source-kind", t("srcRules")));
    item.appendChild(el("span", "ws-source-name", t("srcTypes", { n: num(Object.keys(CATALOGUE).length) })));
    item.appendChild(el("span", "ws-source-note", t("srcRulesNote")));
    box.appendChild(item);
    if (intent && intent.text) {
      var doc = el("div", "ws-source");
      doc.appendChild(el("span", "ws-source-kind", t("srcInput")));
      doc.appendChild(el("span", "ws-source-name", t("srcInputNote", { n: num(intent.text.length) })));
      box.appendChild(doc);
    }
  }

  function offerCard(label, name, body) {
    var card = el("div", "ws-offer");
    card.appendChild(el("span", "ws-offer-label", label));
    card.appendChild(el("span", "ws-offer-note", "JSON"));
    var row = el("div", "ws-offer-actions");
    var dl = el("a", "ws-chip", t("download"));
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
      box.appendChild(el("p", "ws-note", t("studioEmpty")));
    } else if (lastResult.kind === "record") {
      box.appendChild(offerCard(t("studioFindings"), t("studioFindingsFile"), JSON.stringify(lastResult.findings, null, 2)));
    } else {
      box.appendChild(offerCard(t("studioType"), lastResult.info.id + ".json", JSON.stringify(lastResult.info, null, 2)));
    }
  }

  var HANDLERS = { record: handleRecord, type: handleType, number: handleNumber, search: handleSearch };

  function submit() {
    var intent = classify($("#ws-input").value);
    $("#ws-intent").textContent = describe(intent);
    if (intent.kind === "empty") {
      answer([el("p", "ws-note", t("empty"))]);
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
    status.textContent = t("ready");
    status.className = "ws-status is-ready";
    renderSources(null);
    renderStudio();
  }

  init();
})();
