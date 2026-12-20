/**
 * SPDX-License-Identifier: MIT
 * Assistant theme: colour mode, section drawer, menus, table of contents,
 * breadcrumbs, pagination, copy buttons, tabs, the search and ask dialog
 * and the terminal demo. Every word it shows comes from data attributes
 * the layouts fill from front matter; it fetches only same-origin files.
 */

'use strict';

(function () {
  var root = document.documentElement;
  var body = document.body;

  function t(key, fallback) {
    var value = body.getAttribute('data-t-' + key);
    return value || fallback;
  }

  function norm(path) {
    return path.replace(/index\.html$/, '').replace(/\/$/, '') || '/';
  }

  function escapeHtml(text) {
    return String(text).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function announce(text) {
    var status = document.getElementById('sr-status');
    if (status) status.textContent = text;
  }

  /* 1. Three-state colour mode: System, Light, Dark. */
  function initMode() {
    var toggle = document.getElementById('mode-toggle');
    var state = document.getElementById('mode-state');
    if (!toggle) return;
    var order = ['system', 'light', 'dark'];
    function current() {
      var value = root.getAttribute('data-theme');
      return value === 'light' || value === 'dark' ? value : 'system';
    }
    function label(mode) {
      if (!state) return;
      var text = state.getAttribute('data-label-' + mode) || toggle.getAttribute('data-label-' + mode);
      state.textContent = text || mode.charAt(0).toUpperCase() + mode.slice(1);
    }
    function apply(mode) {
      root.setAttribute('data-theme-mode', mode);
      if (mode === 'system') {
        root.removeAttribute('data-theme');
        try { localStorage.removeItem('theme'); } catch (e) { /* storage blocked */ }
      } else {
        root.setAttribute('data-theme', mode);
        try { localStorage.setItem('theme', mode); } catch (e) { /* storage blocked */ }
      }
      label(mode);
    }
    root.setAttribute('data-theme-mode', current());
    label(current());
    toggle.addEventListener('click', function () {
      apply(order[(order.indexOf(current()) + 1) % order.length]);
    });
  }

  /* 2. The section sidebar is a drawer on narrow screens. */
  function initDrawer() {
    var toggle = document.getElementById('navToggle');
    var drawer = document.getElementById('sidebar');
    if (!toggle || !drawer) return;
    function set(open) {
      toggle.setAttribute('aria-expanded', String(open));
      drawer.setAttribute('data-open', String(open));
    }
    set(false);
    toggle.addEventListener('click', function () {
      set(toggle.getAttribute('aria-expanded') !== 'true');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        set(false);
        toggle.focus();
      }
    });
  }

  /* 3. Version menu: a disclosure button over a link list. */
  function initMenus() {
    var pairs = [['verToggle', 'verMenu']];
    var menus = [];
    pairs.forEach(function (ids) {
      var button = document.getElementById(ids[0]);
      var list = document.getElementById(ids[1]);
      if (!button || !list) return;
      menus.push([button, list]);
      button.addEventListener('click', function (e) {
        e.stopPropagation();
        var open = list.hidden;
        closeAll();
        list.hidden = !open;
        button.setAttribute('aria-expanded', String(open));
      });
    });
    function closeAll() {
      menus.forEach(function (m) {
        m[1].hidden = true;
        m[0].setAttribute('aria-expanded', 'false');
      });
    }
    document.addEventListener('click', function (e) {
      if (!e.target.closest('.menu-select')) closeAll();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      menus.forEach(function (m) {
        if (!m[1].hidden) {
          m[1].hidden = true;
          m[0].setAttribute('aria-expanded', 'false');
          m[0].focus();
        }
      });
    });
  }

  /* 4. Mark the current page in the sidebar; build pagination from it. */
  function sidebarLinks() {
    return Array.prototype.slice.call(document.querySelectorAll('#sidebar a[href]'));
  }

  function initCurrent() {
    var here = norm(location.pathname);
    sidebarLinks().forEach(function (a) {
      if (norm(a.pathname) !== here) return;
      a.setAttribute('aria-current', 'page');
      var group = a.closest('details');
      if (group) group.open = true;
    });
  }

  function initPagination() {
    var nav = document.getElementById('pagination');
    if (!nav) return;
    var here = norm(location.pathname);
    var seen = {};
    var links = sidebarLinks().filter(function (a) {
      var key = norm(a.pathname);
      if (a.host !== location.host || seen[key]) return false;
      seen[key] = true;
      return true;
    });
    var index = -1;
    links.forEach(function (a, i) { if (norm(a.pathname) === here) index = i; });
    if (index < 0) return;
    var prev = links[index - 1];
    var next = links[index + 1];
    var html = '';
    if (prev) {
      html += '<a class="prev" href="' + escapeHtml(prev.getAttribute('href')) + '" rel="prev"><span class="pagination-label">' +
        escapeHtml(t('prev', 'Previous')) + '</span><span class="pagination-title">← ' + escapeHtml(prev.textContent.trim()) + '</span></a>';
    }
    if (next) {
      html += '<a class="next" href="' + escapeHtml(next.getAttribute('href')) + '" rel="next"><span class="pagination-label">' +
        escapeHtml(t('next', 'Next')) + '</span><span class="pagination-title">' + escapeHtml(next.textContent.trim()) + ' →</span></a>';
    }
    if (!html) return;
    nav.innerHTML = html;
    nav.hidden = false;
  }

  /* 5. Table of contents from the page's h2 and h3 headings. */
  function slug(text) {
    return text.trim().toLowerCase().replace(/[^\w\s-]/g, '').replace(/\s+/g, '-').substring(0, 60) || 'section';
  }

  function initToc() {
    var toc = document.getElementById('toc');
    var list = document.getElementById('tocList');
    var shell = document.getElementById('docsShell');
    if (!toc || !list) return;
    var headings = document.querySelectorAll('.content h2, .content h3');
    if (!headings.length) {
      if (shell) shell.classList.add('no-toc');
      return;
    }
    Array.prototype.forEach.call(headings, function (h) {
      if (!h.id) {
        var base = slug(h.textContent);
        var candidate = base;
        var n = 1;
        while (document.getElementById(candidate)) { n += 1; candidate = base + '-' + n; }
        h.id = candidate;
      }
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = '#' + h.id;
      a.textContent = h.textContent.trim();
      if (h.tagName === 'H3') a.className = 'h3';
      li.appendChild(a);
      list.appendChild(li);
    });
    toc.hidden = false;
    var bar = document.querySelector('.site-header');
    if (toc.offsetHeight > window.innerHeight - (bar ? bar.offsetHeight : 0)) toc.classList.add('is-long');
  }

  /* 6. Breadcrumbs from the path below the home link, as a list. */
  function homePath() {
    var brand = document.querySelector('.site-header .brand');
    return brand ? norm(brand.pathname) : '/';
  }

  function crumbs() {
    var home = homePath();
    var path = norm(location.pathname);
    var rest = path.indexOf(home) === 0 ? path.slice(home === '/' ? 1 : home.length) : path.slice(1);
    var segments = rest.split('/').filter(Boolean);
    var base = home === '/' ? '' : home;
    var acc = base;
    return segments.map(function (s) {
      acc += '/' + s;
      var label = decodeURIComponent(s).replace(/-/g, ' ').replace(/\b\w/g, function (c) { return c.toUpperCase(); });
      return { label: label, href: acc + '/' };
    });
  }

  function initBreadcrumbs() {
    var nav = document.getElementById('breadcrumbs');
    var list = crumbs();
    if (nav && list.length) {
      var home = document.querySelector('.site-header .brand');
      var html = '<ol><li><a href="' + escapeHtml(home ? home.getAttribute('href') : '/') + '">' + escapeHtml(t('home', 'Home')) + '</a></li>';
      list.forEach(function (c, i) {
        html += '<li class="sep" aria-hidden="true">/</li>';
        html += i === list.length - 1
          ? '<li><span aria-current="page">' + escapeHtml(c.label) + '</span></li>'
          : '<li><a href="' + escapeHtml(c.href) + '">' + escapeHtml(c.label) + '</a></li>';
      });
      nav.innerHTML = html + '</ol>';
      nav.hidden = false;
    }
    var items = [{ '@type': 'ListItem', position: 1, name: t('home', 'Home'), item: location.origin + (homePath() === '/' ? '/' : homePath() + '/') }];
    list.forEach(function (c, i) {
      items.push({ '@type': 'ListItem', position: i + 2, name: c.label, item: location.origin + c.href });
    });
    addJsonLd({ '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: items });
  }

  function addJsonLd(data) {
    var s = document.createElement('script');
    s.type = 'application/ld+json';
    s.textContent = JSON.stringify(data);
    document.head.appendChild(s);
  }

  /* 7. HowTo or FAQPage structured data when the page asks for it. */
  function initStructuredData() {
    var main = document.getElementById('main');
    var kind = main && main.getAttribute('data-jsonld');
    var description = (document.querySelector('meta[name="description"]') || {}).content || '';
    if (kind === 'howto') {
      var steps = Array.prototype.map.call(document.querySelectorAll('.content h2'), function (h, i) {
        return { '@type': 'HowToStep', position: i + 1, name: h.textContent.trim(), url: location.href.split('#')[0] + '#' + h.id };
      });
      if (steps.length > 1) addJsonLd({ '@context': 'https://schema.org', '@type': 'HowTo', name: document.title, description: description, step: steps });
    }
    if (kind === 'faq') {
      var faqs = [];
      Array.prototype.forEach.call(document.querySelectorAll('.content h3'), function (h) {
        var el = h.nextElementSibling;
        var text = '';
        while (el && el.tagName !== 'H3' && el.tagName !== 'H2') { text += el.textContent + ' '; el = el.nextElementSibling; }
        if (text.trim()) faqs.push({ '@type': 'Question', name: h.textContent.trim(), acceptedAnswer: { '@type': 'Answer', text: text.trim() } });
      });
      Array.prototype.forEach.call(document.querySelectorAll('.content details.faq-item'), function (item) {
        var question = item.querySelector('summary');
        var answer = item.querySelector('.faq-answer');
        if (question && answer && answer.textContent.trim()) faqs.push({ '@type': 'Question', name: question.textContent.trim(), acceptedAnswer: { '@type': 'Answer', text: answer.textContent.trim() } });
      });
      if (faqs.length) addJsonLd({ '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: faqs });
    }
  }

  /* 8. Copy buttons on code blocks. */
  /* A wide table scrolls sideways; keyboard users need to reach it. */
  function initScrollables() {
    Array.prototype.forEach.call(document.querySelectorAll('.content table'), function (table) {
      if (table.scrollWidth > table.clientWidth + 1) table.tabIndex = 0;
    });
  }

  function initCopy() {
    Array.prototype.forEach.call(document.querySelectorAll('.content pre'), function (pre) {
      if (!navigator.clipboard || pre.parentNode.classList.contains('code-block')) return;
      var wrap = document.createElement('div');
      wrap.className = 'code-block';
      pre.parentNode.insertBefore(wrap, pre);
      wrap.appendChild(pre);
      var button = document.createElement('button');
      button.type = 'button';
      button.className = 'copy-btn';
      button.setAttribute('aria-label', t('copy-label', 'Copy code'));
      button.textContent = t('copy', 'Copy');
      button.addEventListener('click', function () {
        var text = (pre.querySelector('code') || pre).innerText;
        navigator.clipboard.writeText(text).then(function () {
          button.textContent = t('copied', 'Copied');
          button.classList.add('copied');
          announce(t('copied-status', 'Code copied to clipboard'));
          setTimeout(function () {
            button.textContent = t('copy', 'Copy');
            button.classList.remove('copied');
            announce('');
          }, 1500);
        });
      });
      wrap.appendChild(button);
    });
  }

  /* 9. Tabs: a .tabs group holds a .tab-list of buttons and one
     .tab-panel per button. Without script every panel shows and the
     buttons stay hidden; this adds the tab roles and the selection. */
  function initTabs() {
    Array.prototype.forEach.call(document.querySelectorAll('.tabs'), function (group, g) {
      var list = group.querySelector('.tab-list');
      var tabs = list ? list.querySelectorAll('button') : [];
      var panels = group.querySelectorAll('.tab-panel');
      if (!list || !tabs.length) return;
      var name = group.getAttribute('data-tabs') || 'tabs-' + g;
      list.setAttribute('role', 'tablist');
      if (list.getAttribute('data-label')) list.setAttribute('aria-label', list.getAttribute('data-label'));
      function select(i, focus) {
        Array.prototype.forEach.call(tabs, function (tab, j) {
          var on = i === j;
          tab.setAttribute('aria-selected', String(on));
          tab.tabIndex = on ? 0 : -1;
          if (panels[j]) panels[j].hidden = !on;
        });
        if (focus) tabs[i].focus();
      }
      var start = 0;
      Array.prototype.forEach.call(tabs, function (tab, i) {
        if (tab.hasAttribute('data-selected') || tab.getAttribute('aria-selected') === 'true') start = i;
        tab.id = name + '-t' + i;
        tab.type = 'button';
        tab.setAttribute('role', 'tab');
        if (panels[i]) {
          panels[i].id = name + '-p' + i;
          panels[i].setAttribute('role', 'tabpanel');
          panels[i].setAttribute('aria-labelledby', tab.id);
          panels[i].tabIndex = 0;
          tab.setAttribute('aria-controls', panels[i].id);
        }
        tab.addEventListener('click', function () { select(i, false); });
        tab.addEventListener('keydown', function (e) {
          if (e.key === 'ArrowRight') select((i + 1) % tabs.length, true);
          if (e.key === 'ArrowLeft') select((i - 1 + tabs.length) % tabs.length, true);
        });
      });
      select(start, false);
      group.classList.add('is-ready');
    });
  }

  /* 10. Search and ask: BM25-style postings from a same-origin index. */
  var dialog = document.getElementById('searchDialog');
  var index = null;
  var qa = null;

  /* The index names pages from the site root; a site served below a path
     (a theme gallery, say) finds that root from the index's own URL. */
  function siteUrl(u) {
    var src = dialog && dialog.getAttribute('data-src');
    if (!src || !u || u.charAt(0) !== '/') return u;
    var base = new URL(src, location.href).pathname.replace(/[^/]*$/, '').replace(/\/$/, '');
    return u.indexOf(base + '/') === 0 ? u : base + u;
  }

  function tokens(text) {
    return (String(text).toLowerCase().match(/[\p{L}\p{N}][\p{L}\p{N}_-]+/gu) || []);
  }

  function loadIndex() {
    if (index) return Promise.resolve(index);
    var url = dialog && dialog.getAttribute('data-src');
    if (!url) return Promise.resolve(null);
    return fetch(url).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { index = j; return j; }).catch(function () { return null; });
  }

  function score(query) {
    if (!index || !index.postings) return [];
    var totals = {};
    tokens(query).forEach(function (tok) {
      (index.postings[tok] || []).forEach(function (p) { totals[p[0]] = (totals[p[0]] || 0) + p[1]; });
    });
    return Object.keys(totals).map(function (k) { return [+k, totals[k]]; })
      .sort(function (a, b) { return b[1] - a[1]; }).slice(0, 10);
  }

  function renderResults(query, list) {
    var box = document.getElementById('raSearchResults');
    if (!box) return;
    if (!list.length) {
      box.innerHTML = '<p class="ra-dialog-hint">' + escapeHtml(t('no-match', 'No matches.')) + '</p>';
      return;
    }
    var marks = tokens(query).map(function (tok) { return new RegExp('(' + tok.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'); });
    box.innerHTML = '<ul class="ra-results">' + list.map(function (pair) {
      var doc = index.docs[pair[0]];
      var snippet = escapeHtml((doc.d || '').slice(0, 240));
      marks.forEach(function (re) { snippet = snippet.replace(re, '<mark>$1</mark>'); });
      return '<li><a class="ra-result" href="' + escapeHtml(siteUrl(doc.u)) + '"><span class="ra-result-title">' + escapeHtml(doc.t) +
        '</span><span class="ra-result-url">' + escapeHtml(doc.u) + '</span><span class="ra-result-snippet">' + snippet + '</span></a></li>';
    }).join('') + '</ul>';
  }

  function switchTab(name) {
    var searchTab = document.getElementById('raTabSearch');
    var askTab = document.getElementById('raTabAsk');
    var searchPane = document.getElementById('raSearchPane');
    var askPane = document.getElementById('raAskPane');
    if (!askTab || !askPane) name = 'search';
    if (searchTab) { searchTab.setAttribute('aria-selected', String(name === 'search')); searchTab.tabIndex = name === 'search' ? 0 : -1; }
    if (askTab) { askTab.setAttribute('aria-selected', String(name === 'ask')); askTab.tabIndex = name === 'ask' ? 0 : -1; }
    if (searchPane) searchPane.hidden = name !== 'search';
    if (askPane) askPane.hidden = name !== 'ask';
    var field = document.getElementById(name === 'ask' ? 'raAskInput' : 'raSearchInput');
    if (field) field.focus();
  }

  function openDialog(tab) {
    if (!dialog || typeof dialog.showModal !== 'function') return;
    loadIndex();
    if (!dialog.open) dialog.showModal();
    switchTab(tab || 'search');
  }

  function askLocal(q, out, fallback) {
    var url = dialog.getAttribute('data-href');
    var load = qa ? Promise.resolve(qa) : !url ? Promise.resolve({ pairs: [] }) : fetch(url).then(function (r) { return r.ok ? r.json() : { pairs: [] }; }).catch(function () { return { pairs: [] }; });
    Promise.all([load, loadIndex()]).then(function (res) {
      qa = res[0];
      var asked = tokens(q);
      var best = null;
      var bestScore = 0;
      (qa.pairs || []).forEach(function (p) {
        var known = tokens(p.q);
        var overlap = asked.filter(function (tok) { return known.indexOf(tok) >= 0; }).length;
        var s = overlap / Math.max(1, asked.length, known.length);
        if (s > bestScore) { bestScore = s; best = p; }
      });
      out.hidden = false;
      var notice = fallback ? '<p>' + escapeHtml(t('assistant-fallback', 'The assistant is unavailable. Showing documentation results instead.')) + '</p>' : '';
      if (best && bestScore >= 0.5) {
        out.innerHTML = notice + '<h3>' + escapeHtml(t('answer-direct', 'Direct answer')) + '</h3><p><strong>' + escapeHtml(best.q) + '</strong></p><p>' +
          escapeHtml(best.a) + '</p><p class="ra-meta">' + escapeHtml(t('source', 'Source')) + ': <a href="' + escapeHtml(siteUrl(best.src)) + '">' +
          escapeHtml(best.src) + '</a> · ' + escapeHtml(t('match', 'match')) + ' ' + Math.round(bestScore * 100) + '%</p>';
        return;
      }
      var top = score(q).slice(0, 3).map(function (pair) { return index.docs[pair[0]]; });
      if (!top.length) {
        out.innerHTML = notice + '<h3>' + escapeHtml(t('answer-none', 'No relevant pages found')) + '</h3><p>' + escapeHtml(t('answer-none-lead', 'Try rephrasing the question.')) + '</p>';
        return;
      }
      out.innerHTML = notice + '<h3>' + escapeHtml(t('answer-sources', 'Answer sources')) + '</h3><p>' + escapeHtml(t('answer-sources-lead', 'These pages are most likely to answer your question:')) +
        '</p><ul>' + top.map(function (d) { return '<li><a href="' + escapeHtml(siteUrl(d.u)) + '">' + escapeHtml(d.t) + '</a>: ' + escapeHtml(d.d || '') + '</li>'; }).join('') + '</ul>';
    });
  }

  function ask() {
    var input = document.getElementById('raAskInput');
    var out = document.getElementById('raAskAnswer');
    var q = input && input.value.trim();
    if (!q || !out) return;
    var endpoint = dialog.getAttribute('data-assistant-endpoint');
    if (!endpoint) { askLocal(q, out, false); return; }
    try {
      var target = new URL(endpoint, location.href);
      if (target.origin !== location.origin || !/^https?:$/.test(target.protocol)) throw new Error('Invalid endpoint');
    } catch (error) { askLocal(q, out, true); return; }
    var button = document.getElementById('raAskGo');
    if (button) button.disabled = true;
    var controller = new AbortController();
    var timeout = setTimeout(function () { controller.abort(); }, 10000);
    fetch(target.href, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ question: q }), signal: controller.signal
    }).then(function (response) {
      if (!response.ok) throw new Error('Assistant unavailable');
      return response.json();
    }).then(function (result) {
      if (!result || typeof result.answer !== 'string' || !result.answer.trim()) throw new Error('Invalid answer');
      out.hidden = false;
      out.innerHTML = '<p>' + escapeHtml(result.answer) + '</p>';
    }).catch(function () { askLocal(q, out, true); }).finally(function () {
      clearTimeout(timeout);
      if (button) button.disabled = false;
    });
  }

  function initDialog() {
    if (!dialog) return;
    var opener = document.getElementById('ssg-search-btn');
    if (opener) {
      opener.setAttribute('aria-label', t('search', 'Search'));
      opener.setAttribute('aria-haspopup', 'dialog');
      var text = opener.querySelector('span');
      if (text) text.textContent = t('search', 'Search');
    }
    document.addEventListener('click', function (e) {
      if (!e.target.closest || !e.target.closest('#ssg-search-btn')) return;
      e.preventDefault();
      e.stopImmediatePropagation();
      openDialog('search');
    }, true);
    var close = document.getElementById('raClose');
    if (close) close.addEventListener('click', function () { dialog.close(); });
    dialog.addEventListener('click', function (e) { if (e.target === dialog) dialog.close(); });
    dialog.addEventListener('close', function () { if (opener) opener.focus(); });
    var searchTab = document.getElementById('raTabSearch');
    var askTab = document.getElementById('raTabAsk');
    if (searchTab) searchTab.addEventListener('click', function () { switchTab('search'); });
    if (askTab) askTab.addEventListener('click', function () { switchTab('ask'); });
    [searchTab, askTab].forEach(function (tab) {
      if (!tab || !askTab) return;
      tab.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
          e.preventDefault();
          var next = tab === searchTab ? askTab : searchTab;
          switchTab(next === askTab ? 'ask' : 'search');
          next.focus();
        }
      });
    });
    var input = document.getElementById('raSearchInput');
    var timer;
    if (input) input.addEventListener('input', function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        var q = input.value.trim();
        loadIndex().then(function () { renderResults(q, q ? score(q) : []); });
      }, 80);
    });
    var go = document.getElementById('raAskGo');
    if (go) go.addEventListener('click', ask);
    window.addEventListener('keydown', function (e) {
      if ((e.metaKey || e.ctrlKey) && (e.key === 'k' || e.key === 'K')) {
        e.preventDefault();
        e.stopImmediatePropagation();
        openDialog('search');
      }
    }, true);
    var wanted = new URLSearchParams(location.search).get('open');
    if (wanted === 'ask' || wanted === 'search') openDialog(wanted);
  }

  /* 11. Terminal demo: replies come from the page, not from this file.
     <figure class="tui-demo tui-interactive"> holds a form (#tuiForm, an
     input #tuiInput and a body #tuiBody) and a hidden .tui-replies list
     whose children carry data-match (a regular expression), optional
     data-tool (lines shown first, separated by |) and the reply HTML;
     the child without data-match is the fallback. */
  function initDemo() {
    var form = document.getElementById('tuiForm');
    var out = document.getElementById('tuiBody');
    var input = document.getElementById('tuiInput');
    if (!form || !out || !input) return;
    var figure = form.closest('.tui-demo');
    var replies = figure ? Array.prototype.slice.call(figure.querySelectorAll('.tui-replies > [data-reply]')) : [];
    var keep = out.children.length;
    function emit(cls, html) {
      var p = document.createElement('p');
      p.className = 'tui-line ' + cls;
      p.innerHTML = html;
      out.appendChild(p);
      out.scrollTop = out.scrollHeight;
    }
    function clear() { while (out.children.length > keep) out.removeChild(out.lastChild); }
    function respond(q) {
      if (/^(clear|cls)$/i.test(q)) { clear(); return; }
      var match = null;
      replies.some(function (r) {
        var pattern = r.getAttribute('data-match');
        if (pattern && new RegExp(pattern, 'i').test(q)) { match = r; return true; }
        return false;
      });
      if (!match) {
        replies.some(function (r) { if (!r.getAttribute('data-match')) { match = r; return true; } return false; });
      }
      if (!match) return;
      var tools = match.getAttribute('data-tool');
      if (tools) tools.split('|').forEach(function (line) { emit('tool-live', escapeHtml(line)); });
      emit('reply', match.innerHTML);
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var q = input.value.trim();
      if (!q) return;
      var prompt = form.querySelector('.tui-prompt');
      emit('user-echo', '<span class="tui-prompt">' + escapeHtml(prompt ? prompt.textContent : '›') + '</span>' + escapeHtml(q));
      input.value = '';
      var thinking = form.getAttribute('data-thinking');
      if (!thinking) { respond(q); return; }
      var wait = document.createElement('p');
      wait.className = 'tui-line dim';
      wait.textContent = thinking;
      out.appendChild(wait);
      setTimeout(function () { if (wait.parentNode) out.removeChild(wait); respond(q); }, 350);
    });
    input.addEventListener('keydown', function (e) {
      if (e.ctrlKey && (e.key === 'l' || e.key === 'L')) { e.preventDefault(); clear(); }
    });
  }

  /* 12. Offline support: a same-origin service worker when one is named,
     and an install button in the footer when the browser offers one. */
  function initOffline() {
    var sw = body.getAttribute('data-sw');
    if (sw && 'serviceWorker' in navigator) {
      window.addEventListener('load', function () { navigator.serviceWorker.register(sw).catch(function () { /* optional */ }); });
    }
    window.addEventListener('beforeinstallprompt', function (e) {
      e.preventDefault();
      var footer = document.querySelector('.site-footer');
      if (!footer || footer.querySelector('.install-btn')) return;
      var button = document.createElement('button');
      button.type = 'button';
      button.className = 'btn btn-outline install-btn';
      button.textContent = t('install', 'Install app');
      button.addEventListener('click', function () { e.prompt(); button.remove(); });
      footer.appendChild(button);
    });
  }

  initMode();
  initDrawer();
  initMenus();
  initCurrent();
  initPagination();
  initToc();
  initBreadcrumbs();
  initStructuredData();
  initCopy();
  initScrollables();
  initTabs();
  initDialog();
  initDemo();
  initOffline();
})();

/* lang-switch:start
   The language selector every theme shares. Source:
   shared/lang-switch/lang-switch.js; `python3 scripts/lang_switch.py sync`
   copies it here. The menu is a <details> that works without script; this
   adds what a disclosure lacks: Escape closes it and returns focus to the
   toggle, and a click or tap outside closes it. Each entry also takes the
   page's own same-origin hreflang alternate, so a theme built without the
   i18n plugin (which rewrites data-lang entries) still links to this page's
   translation rather than the locale home. When the menu opens it is
   nudged sideways, if need be, to stay inside the viewport: where the
   toggle sits in a header row varies by theme and by width. */
(function langSwitch() {
  "use strict";
  var boxes = Array.prototype.slice.call(document.querySelectorAll("details.ap-lang"));
  if (!boxes.length) return;
  var alternates = {};
  document.querySelectorAll('link[rel="alternate"][hreflang]').forEach(function (link) {
    var code = (link.getAttribute("hreflang") || "").slice(0, 2).toLowerCase();
    if (!code || code === "x-" || alternates[code]) return;
    try {
      var url = new URL(link.getAttribute("href"), window.location.href);
      if (url.origin === window.location.origin) alternates[code] = url.pathname + url.search + url.hash;
    } catch (err) { /* keep the entry's own link */ }
  });
  boxes.forEach(function (box) {
    box.querySelectorAll(".ap-lang-item[data-lang]").forEach(function (item) {
      var target = alternates[item.getAttribute("data-lang")];
      if (target) item.setAttribute("href", target);
    });
  });
  function keepInView(box) {
    var menu = box.querySelector(".ap-lang-menu");
    if (!menu) return;
    menu.style.removeProperty("translate");
    if (!box.open) return;
    var rect = menu.getBoundingClientRect();
    var edge = 8;
    var shift = 0;
    if (rect.left < edge) shift = edge - rect.left;
    else if (rect.right > window.innerWidth - edge) shift = window.innerWidth - edge - rect.right;
    if (shift) menu.style.setProperty("translate", Math.round(shift) + "px 0");
  }
  boxes.forEach(function (box) {
    box.addEventListener("toggle", function () { keepInView(box); });
  });
  window.addEventListener("resize", function () { boxes.forEach(keepInView); });
  document.addEventListener("click", function (event) {
    boxes.forEach(function (box) {
      if (box.open && !box.contains(event.target)) box.open = false;
    });
  });
  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") return;
    boxes.forEach(function (box) {
      if (!box.open) return;
      var inside = box.contains(document.activeElement);
      box.open = false;
      if (inside) {
        var toggle = box.querySelector("summary");
        if (toggle) toggle.focus();
      }
    });
  });
})();
/* lang-switch:end */
