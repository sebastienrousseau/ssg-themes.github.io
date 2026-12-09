// SPDX-License-Identifier: MIT
//
// A demo engine for the playground, so the theme runs out of the box. It
// parses a small INI dialect (`[section]` headers and `key = value` lines,
// `#` or `;` comments) into JSON, and writes JSON back as INI.
//
// Replace it with your library's WebAssembly build: any ES module whose
// default export initialises the engine (returning a promise) and which
// exports parseJson(text) and stringify(value) plugs into the page. Point
// `playground_engine` in the page's front matter at it.

export default function init() {
  return Promise.resolve();
}

function scalar(raw) {
  const v = raw.trim();
  if (/^".*"$/.test(v)) return v.slice(1, -1);
  if (v === "true" || v === "false") return v === "true";
  if (v !== "" && !Number.isNaN(Number(v))) return Number(v);
  return v;
}

export function parseJson(text) {
  const out = {};
  let section = out;
  text.split("\n").forEach((line, i) => {
    const t = line.trim();
    if (t === "" || t.startsWith("#") || t.startsWith(";")) return;
    const head = t.match(/^\[([A-Za-z0-9_.-]+)\]$/);
    if (head) {
      section = out[head[1]] = out[head[1]] || {};
      return;
    }
    const eq = t.indexOf("=");
    if (eq < 1) throw new Error(`line ${i + 1}: expected key = value or [section]`);
    const key = t.slice(0, eq).trim();
    if (Object.prototype.hasOwnProperty.call(section, key)) {
      throw new Error(`line ${i + 1}: duplicate key "${key}"`);
    }
    section[key] = scalar(t.slice(eq + 1));
  });
  return out;
}

function line(key, value) {
  return `${key} = ${typeof value === "string" && /^\s|\s$|^$/.test(value) ? JSON.stringify(value) : value}`;
}

export function stringify(value) {
  if (value === null || typeof value !== "object" || Array.isArray(value)) {
    throw new Error("only an object of keys and sections can be written as INI");
  }
  const top = [];
  const sections = [];
  for (const [k, v] of Object.entries(value)) {
    if (v !== null && typeof v === "object") {
      sections.push(`[${k}]`, ...Object.entries(v).map(([kk, vv]) => line(kk, vv)), "");
    } else {
      top.push(line(k, v));
    }
  }
  return [...top, ...(top.length ? [""] : []), ...sections].join("\n").trimEnd() + "\n";
}
