/* Docs search and Ask the docs. Loaded by main.js the first time the
 * search field is used, so pages that never search never pay for it.
 *
 * Everything runs here, in the browser, against assets/search-<lang>.json,
 * which themes/docs/tools/build_search.py writes from the Markdown pages.
 * No query, keystroke or result leaves the page.
 *
 * Ranking: BM25 over heading sections. The query is folded, stripped of
 * stop words and stemmed with the rules shipped in the index (the same
 * table the build script used), then widened with misspelling repair
 * (letter trigrams), the synonym vocabulary and each term's nearest
 * neighbours from the build-time word vectors, each at a lower weight.
 *
 * Answers are extractive: sentences from the best sections, chosen by how
 * much of the question they cover, each with a link to its section. When
 * the best section covers too little of the question, the panel says the
 * docs do not answer it rather than quoting something loosely related. */
(function () {
  "use strict";

  var box = document.querySelector("[data-find]");
  if (!box) return;
  var input = box.querySelector("input");
  var panel = document.getElementById("find-panel");
  var L = box.dataset;
  var idx = null, N = 0, df = {}, vocab = [], tri = {};
  var active = -1, options = [], ask = false, timer = 0;
  var K1 = 1.2, B = 0.75;
  var ASK_WORDS = /^(how|what|why|when|where|which|who|can|does|do|is|are|should|will|comment|pourquoi|quand|ou|quel|quelle|quels|quelles|qui|est|peut|faut|dois|puis)\b/;

  function fold(s) {
    return s.toLowerCase().normalize("NFKD").replace(/[\u0300-\u036f]/g, "");
  }
  function stem(w) {
    var rules = idx.stem, min = idx.min;
    for (var i = 0; i < rules.length; i++) {
      var suf = rules[i][0], rep = rules[i][1];
      if (w.length > suf.length - 1 && w.slice(-suf.length) === suf && w.length - suf.length + rep.length >= min) {
        w = w.slice(0, w.length - suf.length) + rep;
        break;
      }
    }
    if (w.length > min + 1 && w.charAt(w.length - 1) === "e") w = w.slice(0, -1);
    return w;
  }
  var stopSet = {};
  function words(text) {
    var out = [], m = fold(text).match(/[a-z0-9]+/g) || [];
    for (var i = 0; i < m.length; i++) {
      var w = m[i];
      if (stopSet[w] || (w.length < 2 && !/^\d$/.test(w))) continue;
      out.push(stem(w));
    }
    return out;
  }
  function trigrams(w) {
    var s = " " + w + " ", out = [];
    for (var i = 0; i < s.length - 2; i++) out.push(s.substr(i, 3));
    return out;
  }

  function prep() {
    var i;
    for (i = 0; i < idx.stop.length; i++) stopSet[idx.stop[i]] = 1;
    N = idx.s.length;
    for (var t in idx.post) {
      df[t] = idx.post[t].length / 2;
      vocab.push(t);
      if (t.length > 3 && !/^\d+$/.test(t)) {
        var g = trigrams(t);
        for (i = 0; i < g.length; i++) (tri[g[i]] = tri[g[i]] || []).push(t);
      }
    }
  }
  function idf(t) { return Math.log(1 + (N - df[t] + 0.5) / (df[t] + 0.5)); }

  /* Closest known term by Dice over letter trigrams, for a word the
   * index has never seen. */
  function repair(w) {
    if (w.length < 4) return null;
    var g = trigrams(w), seen = {}, best = null, bestScore = 0.5;
    for (var i = 0; i < g.length; i++) {
      var list = tri[g[i]] || [];
      for (var j = 0; j < list.length; j++) seen[list[j]] = (seen[list[j]] || 0) + 1;
    }
    for (var t in seen) {
      var d = (2 * seen[t]) / (g.length + trigrams(t).length);
      if (d > bestScore) { bestScore = d; best = t; }
    }
    return best;
  }

  function hasPrefix(t) {
    if (t.length < 3) return false;
    for (var v = 0; v < vocab.length; v++) if (vocab[v].lastIndexOf(t, 0) === 0) return true;
    return false;
  }

  /* stem -> weight, and the stems the reader actually typed. */
  function expand(q) {
    var base = words(q), w = {}, typed = [];
    function add(t, x) { if (idx.post[t] && (w[t] || 0) < x) w[t] = x; }
    for (var i = 0; i < base.length; i++) {
      var t = base[i];
      if (!idx.post[t] && !idx.syn[t] && !hasPrefix(t)) t = repair(t) || t;
      if (typed.indexOf(t) < 0) typed.push(t);
      add(t, 1);
      // Search as you type: a short word also finds longer words it starts.
      if (t.length >= 3) {
        for (var v = 0, n = 0; v < vocab.length && n < 6; v++) {
          if (vocab[v] !== t && vocab[v].lastIndexOf(t, 0) === 0) { add(vocab[v], 0.7); n++; }
        }
      }
      var syn = idx.syn[t] || [], near = idx.near[t] || [];
      for (var j = 0; j < syn.length; j++) add(syn[j], 0.5);
      for (var k = 0; k < near.length; k++) add(near[k], 0.25);
    }
    return { w: w, typed: typed };
  }

  function rank(ex) {
    var score = {}, cover = {};
    for (var t in ex.w) {
      var p = idx.post[t], f = idf(t), typedTerm = ex.typed.indexOf(t) > -1;
      for (var i = 0; i < p.length; i += 2) {
        var s = p[i], tf = p[i + 1], len = idx.s[s].l;
        score[s] = (score[s] || 0) + ex.w[t] * f * (tf * (K1 + 1)) / (tf + K1 * (1 - B + B * len / idx.avg));
        if (typedTerm) cover[s] = (cover[s] || 0) + 1;
      }
    }
    var out = [];
    for (var key in score) {
      var c = ex.typed.length ? (cover[key] || 0) / ex.typed.length : 0;
      out.push({ s: +key, score: score[key] * (0.5 + 0.5 * c), cover: c });
    }
    out.sort(function (a, b) { return b.score - a.score; });
    var perPage = {}, kept = [];
    for (var n = 0; n < out.length && kept.length < 8; n++) {
      var pg = idx.s[out[n].s].p;
      perPage[pg] = (perPage[pg] || 0) + 1;
      if (perPage[pg] <= 3) kept.push(out[n]);
    }
    return kept;
  }

  function sentences(text) {
    return text.split(/\n|(?:[.!?](?=\s+[A-Z\u00c0-\u00dd`"\u00ab(]))/).map(function (s) {
      return s.trim();
    }).filter(function (s) { return s.length > 24; });
  }
  function sentenceScore(s, ex) {
    var seen = {}, sc = 0, ws = words(s);
    for (var i = 0; i < ws.length; i++) {
      var t = ws[i];
      if (ex.w[t] && !seen[t]) { seen[t] = 1; sc += ex.w[t] * idf(t); }
    }
    return sc / (1 + Math.max(0, ws.length - 30) / 30);
  }

  function answer(hits, ex) {
    if (!hits.length || hits[0].cover < 0.5) return null;
    var cands = [];
    for (var h = 0; h < Math.min(3, hits.length); h++) {
      var sec = idx.s[hits[h].s], list = sentences(sec.x);
      for (var i = 0; i < list.length; i++) {
        // The section heading is context for every sentence under it.
        var sc = sentenceScore(list[i] + " " + sec.t, ex) * (1 - h * 0.15) * (1 - Math.min(i, 5) * 0.03);
        if (sc > 0) cands.push({ text: list[i], score: sc, hit: h, pos: i });
      }
    }
    if (!cands.length) return null;
    cands = cands.filter(function (c) { return sentenceScore(c.text, ex) > 0; });
    if (!cands.length) return null;
    cands.sort(function (a, b) { return b.score - a.score; });
    var best = cands[0].score, picked = [];
    for (var c = 0; c < cands.length && picked.length < 3; c++) {
      if (cands[c].score >= best * 0.45) picked.push(cands[c]);
    }
    picked.sort(function (a, b) { return a.hit - b.hit || a.pos - b.pos; });
    return picked;
  }

  /* ---- rendering: DOM nodes only, never markup from strings ---- */
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  function highlight(node, text, ex) {
    var re = /[\p{L}\p{N}]+|[^\p{L}\p{N}]+/gu, m;
    while ((m = re.exec(text))) {
      var part = m[0], t = /[\p{L}\p{N}]/u.test(part) ? stem(fold(part)) : "";
      if (t && ex.w[t] && !stopSet[fold(part)]) node.appendChild(el("mark", null, part));
      else node.appendChild(document.createTextNode(part));
    }
  }
  function sectionUrl(sec) {
    return idx.pages[sec.p].u + (sec.a ? "#" + sec.a : "");
  }
  function snippet(sec, ex) {
    var list = sentences(sec.x), best = list[0] || sec.x, bestScore = -1;
    for (var i = 0; i < list.length; i++) {
      var sc = sentenceScore(list[i], ex);
      if (sc > bestScore) { bestScore = sc; best = list[i]; }
    }
    return best.length > 180 ? best.slice(0, 177).replace(/\s+\S*$/, "") + "\u2026" : best;
  }

  function render(q) {
    panel.textContent = "";
    options = [];
    active = -1;
    input.removeAttribute("aria-activedescendant");
    var status = el("p", "find-status");
    status.setAttribute("role", "status");
    if (!q.trim()) { close(); return; }
    open();
    if (!idx) { status.textContent = L.loading; panel.appendChild(status); return; }
    var ex = expand(q), hits = rank(ex);
    var asking = ask || /\?\s*$/.test(q) || ASK_WORDS.test(fold(q.trim())) || words(q).length >= 4;

    if (asking) {
      var a = answer(hits, ex), card = el("div", "find-answer");
      var head = el("p", "find-answer-h", L.answer);
      card.appendChild(head);
      if (a) {
        var body = el("p", "find-answer-t"), cited = [];
        for (var i = 0; i < a.length; i++) {
          var hit = hits[a[i].hit], n = cited.indexOf(hit.s);
          if (n < 0) { cited.push(hit.s); n = cited.length - 1; }
          highlight(body, a[i].text.replace(/[.:]?$/, ". "), ex);
          var cite = el("a", "find-cite", "[" + (n + 1) + "]");
          cite.href = sectionUrl(idx.s[hit.s]);
          cite.setAttribute("aria-label", L.sources + " " + (n + 1) + ": " + idx.s[hit.s].t);
          body.appendChild(cite);
          body.appendChild(document.createTextNode(" "));
        }
        card.appendChild(body);
        var src = el("ol", "find-sources");
        for (var c = 0; c < cited.length; c++) {
          var s = idx.s[cited[c]], li = el("li"), link = el("a", null, idx.pages[s.p].t + (s.a ? " \u203a " + s.t : ""));
          link.href = sectionUrl(s);
          li.appendChild(link);
          src.appendChild(li);
        }
        card.appendChild(src);
        card.appendChild(el("p", "find-answer-note", L.answerNote));
      } else {
        card.appendChild(el("p", "find-answer-t", L.noAnswer));
      }
      panel.appendChild(card);
    }

    status.textContent = hits.length ? L.count.replace("{n}", hits.length) : L.none;
    panel.appendChild(status);
    if (hits.length) {
      var list = el("ul", "find-list");
      list.id = "find-list";
      list.setAttribute("role", "listbox");
      list.setAttribute("aria-label", L.results);
      for (var h = 0; h < hits.length; h++) {
        var sec = idx.s[hits[h].s], item = el("li");
        item.setAttribute("role", "presentation");
        var opt = el("a", "find-opt");
        opt.id = "find-o-" + h;
        opt.href = sectionUrl(sec);
        opt.setAttribute("role", "option");
        opt.setAttribute("aria-selected", "false");
        opt.tabIndex = -1;
        var where = el("span", "find-where", idx.pages[sec.p].g ? idx.pages[sec.p].g + " \u203a " + idx.pages[sec.p].t : idx.pages[sec.p].t);
        var title = el("span", "find-title");
        highlight(title, sec.t, ex);
        var snip = el("span", "find-snip");
        highlight(snip, snippet(sec, ex), ex);
        opt.appendChild(title);
        opt.appendChild(where);
        opt.appendChild(snip);
        item.appendChild(opt);
        list.appendChild(item);
        options.push(opt);
      }
      panel.appendChild(list);
      input.setAttribute("aria-controls", "find-list");
    }
    panel.appendChild(el("p", "find-hint", L.hint));
  }

  function open() { panel.hidden = false; input.setAttribute("aria-expanded", "true"); box.classList.add("is-open"); }
  function close() {
    panel.hidden = true;
    input.setAttribute("aria-expanded", "false");
    input.removeAttribute("aria-activedescendant");
    box.classList.remove("is-open");
    active = -1;
  }
  function move(d) {
    if (!options.length) return;
    if (active > -1) options[active].setAttribute("aria-selected", "false");
    active = (active + d + options.length) % options.length;
    options[active].setAttribute("aria-selected", "true");
    input.setAttribute("aria-activedescendant", options[active].id);
    options[active].scrollIntoView({ block: "nearest" });
  }

  input.addEventListener("input", function () {
    clearTimeout(timer);
    timer = setTimeout(function () { render(input.value); }, 60);
  });
  input.addEventListener("keydown", function (e) {
    if (e.key === "ArrowDown") { move(1); e.preventDefault(); }
    else if (e.key === "ArrowUp") { move(-1); e.preventDefault(); }
    else if (e.key === "Enter") {
      var target = active > -1 ? options[active] : null;
      if (target) { e.preventDefault(); window.location.href = target.href; }
      else if (input.value.trim()) { e.preventDefault(); ask = true; render(input.value); }
    } else if (e.key === "Escape") {
      if (!panel.hidden) { close(); e.stopPropagation(); }
      else { input.value = ""; ask = false; input.blur(); }
    }
  });
  input.addEventListener("focus", function () { if (input.value.trim()) render(input.value); });
  box.addEventListener("focusout", function (e) {
    if (!e.relatedTarget || !box.contains(e.relatedTarget)) close();
  });
  document.addEventListener("pointerdown", function (e) {
    if (!box.contains(e.target)) close();
  });

  window.DocsFind = {
    ask: function (q) {
      ask = true;
      if (q) input.value = q;
      input.focus();
      render(input.value);
    }
  };

  fetch(L.index, { credentials: "same-origin" })
    .then(function (r) { return r.json(); })
    .then(function (d) { idx = d; prep(); if (input.value.trim()) render(input.value); })
    .catch(function () { idx = null; });
})();
