// SPDX-License-Identifier: MIT
// Sample playground engine for the Document theme. It checks a document
// with the parser built into the browser; a site replaces this file with
// one that loads its own engine (for example a WebAssembly build). It is
// loaded only by the playground page, so other pages stay light.
const source = document.getElementById("playground-xml");
const check = document.getElementById("btn-check");
const clear = document.getElementById("btn-clear");
const output = document.getElementById("output-view");
const root = document.getElementById("stat-root");
const nodes = document.getElementById("stat-nodes");
const fr = document.documentElement.lang.startsWith("fr");
const text = fr
  ? { ok: "Document bien formé.", bad: "Erreur : ", empty: "Collez un document à vérifier." }
  : { ok: "Well-formed document.", bad: "Error: ", empty: "Paste a document to check." };

function run() {
  const value = source.value.trim();
  if (!value) {
    output.textContent = text.empty;
    root.textContent = nodes.textContent = "—";
    return;
  }
  const doc = new DOMParser().parseFromString(value, "application/xml");
  const error = doc.querySelector("parsererror");
  if (error) {
    output.textContent = text.bad + error.textContent.trim().split("\n")[0];
    root.textContent = nodes.textContent = "—";
    return;
  }
  root.textContent = doc.documentElement.nodeName;
  nodes.textContent = String(doc.getElementsByTagName("*").length);
  output.textContent = text.ok + "\n\n" + new XMLSerializer().serializeToString(doc);
}

if (source && check && clear && output && root && nodes) {
  check.addEventListener("click", run);
  clear.addEventListener("click", () => {
    source.value = "";
    run();
    source.focus();
  });
}
