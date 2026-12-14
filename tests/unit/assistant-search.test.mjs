// SPDX-License-Identifier: Apache-2.0 OR MIT
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';

const source = readFileSync('themes/assistant/_layouts/main.js', 'utf8');
const code = source.slice(source.indexOf('  var dialog = document.getElementById(\'searchDialog\');'), source.indexOf('  function initDialog()'));

async function question(endpoint, endpointResponse) {
  const output = { hidden: true, innerHTML: '' };
  const button = {};
  const calls = [];
  const attrs = { 'data-src': '/search.json', 'data-href': '', 'data-assistant-endpoint': endpoint };
  const elements = { searchDialog: { getAttribute: key => attrs[key] }, raAskInput: { value: 'install' }, raAskAnswer: output, raAskGo: button };
  const fetch = async (url, options) => {
    calls.push([url, options]);
    if (options) return endpointResponse;
    return { ok: true, json: async () => ({ docs: [{ u: '/guide/', t: 'Install guide', d: 'Installation steps' }], postings: { install: [[0, 1]] } }) };
  };
  const context = { document: { getElementById: id => elements[id] }, location: { href: 'https://example.com/', origin: 'https://example.com' }, URL, AbortController, setTimeout, clearTimeout, fetch, Promise, t: (key, fallback) => fallback, escapeHtml: text => String(text).replaceAll('<', '&lt;').replaceAll('>', '&gt;') };
  runInNewContext(code + '\nask();', context);
  await new Promise(resolve => setTimeout(resolve, 30));
  return { output, calls, button };
}

test('local documentation search works without a Q&A file or endpoint', async () => {
  const { output, calls } = await question('', null);
  assert.match(output.innerHTML, /Install guide/);
  assert.equal(calls.length, 1);
});

test('configured same-origin assistant returns escaped text', async () => {
  const { output, calls } = await question('/api/ask', { ok: true, json: async () => ({ answer: '<answer>' }) });
  assert.equal(output.innerHTML, '<p>&lt;answer&gt;</p>');
  assert.equal(JSON.parse(calls[0][1].body).question, 'install');
});

test('failed or external endpoints fall back to local documentation', async () => {
  for (const endpoint of ['/api/ask', 'https://external.example/ask']) {
    const { output, calls } = await question(endpoint, { ok: false });
    assert.match(output.innerHTML, /unavailable/);
    assert.match(output.innerHTML, /Install guide/);
    assert.ok(calls.every(([url]) => !url.startsWith('https://external.example/')));
  }
});
