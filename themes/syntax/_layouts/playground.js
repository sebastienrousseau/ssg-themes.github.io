// SPDX-License-Identifier: MIT
//
// The playground drives an engine module named by the page: the element
// #playground carries its URL (data-engine), a JSON file of example
// documents (data-examples), the engine's display name and the source
// format's name. The engine is instantiated once, on the first click, so a
// visitor who only reads the page never downloads it.
//
// Engine contract: the module's default export initialises it and returns a
// promise; it exports parseJson(text) -> value and stringify(value) -> text.
//
// Progressive enhancement: the editor and the prose are in the HTML. This
// file only fills the example and wires the buttons to the engine.
(function () {
  "use strict";

  var host = document.getElementById("playground");
  var input = document.getElementById("playInput");
  var output = document.getElementById("playOutput");
  var status = document.getElementById("playStatus");
  var timing = document.getElementById("playTiming");
  var run = document.getElementById("playRun");
  var back = document.getElementById("playBack");
  var example = document.getElementById("playExample");
  if (!host || !input || !output || !run) return;

  var ENGINE_URL = host.getAttribute("data-engine") || "";
  var EXAMPLES_URL = host.getAttribute("data-examples") || "";
  var ENGINE_NAME = host.getAttribute("data-engine-name") || "the engine";
  var FORMAT = host.getAttribute("data-format") || "the source format";

  var examples = null;
  function loadExamples() {
    if (!examples) {
      examples = EXAMPLES_URL
        ? fetch(EXAMPLES_URL).then(function (r) {
            if (!r.ok) throw new Error("examples: HTTP " + r.status);
            return r.json();
          })
        : Promise.resolve({});
    }
    return examples;
  }

  var engine = null;
  function load() {
    if (!engine) {
      setStatus("Loading the engine, once.", "");
      engine = import(ENGINE_URL).then(function (m) {
        return m.default().then(function () { return m; });
      });
    }
    return engine;
  }

  function setStatus(text, kind) {
    status.textContent = text;
    status.className = "play-status" + (kind ? " " + kind : "");
  }

  function show(text, isError) {
    output.textContent = text;
    output.className = "play-output" + (isError ? " is-error" : "");
  }

  function toJson() {
    var source = input.value;
    if (!source.trim()) {
      show("{}", false);
      setStatus("Empty input parses to an empty document.", "is-ok");
      timing.textContent = "";
      return;
    }
    load().then(function (m) {
      var t0 = performance.now();
      var value = m.parseJson(source);
      var ms = performance.now() - t0;
      show(JSON.stringify(value, null, 2), false);
      setStatus("Valid " + FORMAT + ".", "is-ok");
      timing.textContent = "Parsed in " + ms.toFixed(2) + " ms by " + ENGINE_NAME + ", in this tab. Nothing was sent anywhere.";
    }).catch(function (e) {
      show(String(e && e.message ? e.message : e), true);
      setStatus("The parser refused the input.", "is-error");
      timing.textContent = "";
    });
  }

  function toSource() {
    var text = output.textContent;
    var value;
    try {
      value = JSON.parse(text);
    } catch (e) {
      setStatus("Convert to JSON first; the result panel must hold JSON.", "is-error");
      return;
    }
    load().then(function (m) {
      var t0 = performance.now();
      var text = m.stringify(value);
      var ms = performance.now() - t0;
      input.value = text;
      setStatus("Serialised back to " + FORMAT + ".", "is-ok");
      timing.textContent = "Serialised in " + ms.toFixed(2) + " ms. Comments are not part of the data model, so they do not come back.";
      input.focus();
    }).catch(function (e) {
      setStatus(String(e && e.message ? e.message : e), "is-error");
    });
  }

  run.addEventListener("click", toJson);
  if (back) back.addEventListener("click", toSource);

  function useExample(key, convert) {
    return loadExamples().then(function (all) {
      if (typeof all[key] === "string") {
        input.value = all[key];
        if (convert) toJson();
      }
    }).catch(function (e) {
      setStatus(String(e && e.message ? e.message : e), "is-error");
    });
  }
  if (example) {
    example.addEventListener("click", function () { useExample("simple", true); });
  }
  var complex = document.getElementById("playExampleComplex");
  if (complex) {
    complex.addEventListener("click", function () { useExample("complex", true); });
  }
  // The editor starts with the simple example, so there is something to run.
  if (!input.value.trim()) useExample("simple", false);
  input.addEventListener("keydown", function (event) {
    if ((event.metaKey || event.ctrlKey) && event.key === "Enter") {
      event.preventDefault();
      toJson();
    }
  });
})();
