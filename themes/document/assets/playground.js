// SPDX-License-Identifier: MIT
// Sample playground engine for the Document theme. It checks that a document
// is well-formed with the small scanner below: the input is read as a string,
// never parsed into a DOM, and every result is written as text. A site
// replaces this file with one that loads its own engine (for example a
// WebAssembly build). Only the playground page loads it, so other pages stay
// light. It does not resolve entities or validate against a DTD.

const NAME = /[\p{L}_:][\p{L}\p{N}_.:·-]*/uy;
const SPACE = /\s*/y;
const DOCTYPE = /<!DOCTYPE(?:[^>[]|\[[^\]]*\])*>/y;

function fail(code, at, name = "", expected = "") {
  throw Object.assign(new Error(code), { code, at, name, expected });
}

function match(pattern, s, i) {
  pattern.lastIndex = i;
  const found = pattern.exec(s);
  return found ? found[0] : "";
}

function skipPast(s, i, open, close, code) {
  const end = s.indexOf(close, i + open.length);
  if (end < 0) fail(code, i);
  return end + close.length;
}

function readName(s, i) {
  const name = match(NAME, s, i);
  if (!name) fail("tag", i);
  return name;
}

function readAttribute(s, i, seen) {
  const name = match(NAME, s, i);
  if (!name) fail("attribute", i);
  if (seen.has(name)) fail("duplicate", i, name);
  seen.add(name);
  let at = i + name.length;
  at += match(SPACE, s, at).length;
  if (s[at] !== "=") fail("attribute", at);
  at += 1 + match(SPACE, s, at + 1).length;
  const quote = s[at];
  const end = s.indexOf(quote, at + 1);
  if ((quote !== '"' && quote !== "'") || end < 0) fail("attribute", at);
  if (s.slice(at + 1, end).includes("<")) fail("attribute", at);
  return end + 1;
}

// Returns where the tag ends and whether it closed itself (`/>`).
function readAttributes(s, i) {
  const seen = new Set();
  let at = i;
  for (;;) {
    const gap = match(SPACE, s, at).length;
    at += gap;
    if (at >= s.length) fail("tag", at);
    if (s[at] === ">") return { end: at + 1, empty: false };
    if (s.startsWith("/>", at)) return { end: at + 2, empty: true };
    if (!gap) fail("attribute", at);
    at = readAttribute(s, at, seen);
  }
}

function openTag(s, state, i) {
  const name = readName(s, i + 1);
  if (!state.stack.length && state.root) fail("roots", i, name);
  const { end, empty } = readAttributes(s, i + 1 + name.length);
  state.root ||= name;
  state.count += 1;
  if (!empty) state.stack.push({ name, at: i });
  return end;
}

function closeTag(s, state, i) {
  const name = readName(s, i + 2);
  const at = i + 2 + name.length + match(SPACE, s, i + 2 + name.length).length;
  if (s[at] !== ">") fail("tag", at);
  const open = state.stack.pop();
  if (!open) fail("stray", i, name);
  if (open.name !== name) fail("mismatch", i, name, open.name);
  return at + 1;
}

function special(s, state, i) {
  const inRoot = state.stack.length > 0;
  if (s.startsWith("<!--", i)) return skipPast(s, i, "<!--", "-->", "comment");
  if (s.startsWith("<?", i)) return skipPast(s, i, "<?", "?>", "pi");
  if (s.startsWith("<![CDATA[", i)) {
    if (!inRoot) fail("text", i);
    return skipPast(s, i, "<![CDATA[", "]]>", "cdata");
  }
  if (inRoot || state.root) fail("tag", i);
  const doctype = match(DOCTYPE, s, i);
  if (!doctype) fail("doctype", i);
  return i + doctype.length;
}

function markup(s, state, i) {
  if (s[i + 1] === "!" || s[i + 1] === "?") return special(s, state, i);
  if (s[i + 1] === "/") return closeTag(s, state, i);
  return openTag(s, state, i);
}

// Text is allowed anywhere inside the root; outside it only white space is.
function step(s, state) {
  const lt = s.indexOf("<", state.i);
  const end = lt < 0 ? s.length : lt;
  const stray = state.stack.length ? null : /\S/.exec(s.slice(state.i, end));
  if (stray) fail("text", state.i + stray.index);
  return lt < 0 ? s.length : markup(s, state, lt);
}

function position(s, at) {
  const lines = s.slice(0, at).split(/\r\n|\r|\n/);
  return { line: lines.length, column: lines[lines.length - 1].length + 1 };
}

export function checkXml(s) {
  const state = { stack: [], root: "", count: 0, i: 0 };
  try {
    while (state.i < s.length) state.i = step(s, state);
    const open = state.stack.pop();
    if (open) fail("unclosed", open.at, open.name);
    if (!state.root) fail("no-root", s.length);
    return { ok: true, root: state.root, count: state.count };
  } catch (error) {
    if (!error.code) throw error;
    const { code, name, expected } = error;
    return { ok: false, code, name, expected, ...position(s, error.at) };
  }
}

const MESSAGES = {
  en: {
    ok: "Well-formed document.", bad: "Error: ", empty: "Paste a document to check.",
    at: (r) => ` (line ${r.line}, column ${r.column})`,
    unclosed: (r) => `<${r.name}> is never closed`,
    mismatch: (r) => `</${r.name}> does not close <${r.expected}>`,
    stray: (r) => `</${r.name}> has no opening tag`,
    attribute: () => "malformed attribute",
    duplicate: (r) => `attribute ${r.name} appears twice`,
    roots: () => "more than one root element",
    text: () => "text outside the root element",
    comment: () => "unterminated comment",
    cdata: () => "unterminated CDATA section",
    pi: () => "unterminated processing instruction",
    doctype: () => "unterminated or misplaced DOCTYPE",
    tag: () => "malformed tag",
    "no-root": () => "no root element",
  },
  fr: {
    ok: "Document bien formé.", bad: "Erreur : ", empty: "Collez un document à vérifier.",
    at: (r) => ` (ligne ${r.line}, colonne ${r.column})`,
    unclosed: (r) => `<${r.name}> n’est jamais fermé`,
    mismatch: (r) => `</${r.name}> ne ferme pas <${r.expected}>`,
    stray: (r) => `</${r.name}> n’a pas de balise ouvrante`,
    attribute: () => "attribut mal formé",
    duplicate: (r) => `l’attribut ${r.name} apparaît deux fois`,
    roots: () => "plus d’un élément racine",
    text: () => "texte hors de l’élément racine",
    comment: () => "commentaire non terminé",
    cdata: () => "section CDATA non terminée",
    pi: () => "instruction de traitement non terminée",
    doctype: () => "DOCTYPE non terminé ou mal placé",
    tag: () => "balise mal formée",
    "no-root": () => "aucun élément racine",
  },
};

function wire(get, lang) {
  const [source, check, clear, output, root, nodes] = ["playground-xml", "btn-check",
    "btn-clear", "output-view", "stat-root", "stat-nodes"].map(get);
  if (!(source && check && clear && output && root && nodes)) return;
  const text = MESSAGES[lang.startsWith("fr") ? "fr" : "en"];
  const run = () => {
    const value = source.value;
    const result = value.trim() ? checkXml(value) : null;
    root.textContent = result?.ok ? result.root : "—";
    nodes.textContent = result?.ok ? String(result.count) : "—";
    if (!result) output.textContent = text.empty;
    else if (result.ok) output.textContent = `${text.ok}\n\n${value.trim()}`;
    else output.textContent = text.bad + text[result.code](result) + text.at(result);
  };
  check.addEventListener("click", run);
  clear.addEventListener("click", () => {
    source.value = "";
    run();
    source.focus();
  });
}

if (typeof document !== "undefined") {
  wire((id) => document.getElementById(id), document.documentElement.lang);
}
