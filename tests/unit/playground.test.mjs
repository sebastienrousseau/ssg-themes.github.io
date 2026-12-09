// SPDX-License-Identifier: MIT
// The Document theme's sample playground checks XML with its own scanner,
// so user input is never parsed into a DOM. Run with `node --test`.
import { test } from "node:test";
import assert from "node:assert/strict";
import { checkXml } from "../../themes/document/assets/playground.js";

const fails = (source, code, line, column) => {
  const result = checkXml(source);
  assert.equal(result.ok, false, `expected ${code} for ${JSON.stringify(source)}`);
  assert.equal(result.code, code);
  assert.deepEqual([result.line, result.column], [line, column]);
  return result;
};

test("reports the root element and the element count", () => {
  const source = '<?xml version="1.0"?>\n<!DOCTYPE note [<!ENTITY a "b">]>\n' +
    "<!-- c --><note a='1' b=\"2\"><to>Ada</to><br/><![CDATA[<x>]]><?pi x?></note>\n";
  assert.deepEqual(checkXml(source), { ok: true, root: "note", count: 3 });
});

test("accepts names with letters beyond ASCII", () => {
  assert.deepEqual(checkXml("<café><x:é-1/></café>"), { ok: true, root: "café", count: 2 });
});

test("unclosed and mismatched tags", () => {
  assert.equal(fails("<a>\n  <b>\n</a>", "mismatch", 3, 1).expected, "b");
  assert.equal(fails("<a>\n  <b></b>", "unclosed", 1, 1).name, "a");
});

test("a closing tag with nothing open", () => {
  fails("<a/></b>", "stray", 1, 5);
});

test("bad attributes", () => {
  fails('<a b="1"c="2"/>', "attribute", 1, 9);
  fails("<a b=1/>", "attribute", 1, 6);
  fails('<a b="1/>', "attribute", 1, 6);
  fails('<a b="<"/>', "attribute", 1, 6);
  fails("<a b/>", "attribute", 1, 5);
  assert.equal(fails('<a b="1" b="2"/>', "duplicate", 1, 10).name, "b");
});

test("more than one root, and text outside it", () => {
  fails("<a/>\n<b/>", "roots", 2, 1);
  fails("<a/> tail", "text", 1, 6);
  fails("lead <a/>", "text", 1, 1);
  fails("<![CDATA[x]]><a/>", "text", 1, 1);
});

test("unterminated comment, CDATA, processing instruction and DOCTYPE", () => {
  fails("<a/>\n<!-- open", "comment", 2, 1);
  fails("<a><![CDATA[x</a>", "cdata", 1, 4);
  fails("<?xml version='1.0'", "pi", 1, 1);
  fails("<!DOCTYPE a [<!ENTITY x 'y'>", "doctype", 1, 1);
});

test("malformed tags and an empty document", () => {
  fails("<a><1/></a>", "tag", 1, 5);
  fails("<a></a x>", "tag", 1, 8);
  fails("<a", "tag", 1, 3);
  fails("<!-- only -->", "no-root", 1, 14);
});

test("lines count CRLF once", () => {
  fails("<a>\r\n<b>\r\n</a>", "mismatch", 3, 1);
});
