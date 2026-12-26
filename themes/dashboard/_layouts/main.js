/*
 * Dashboard: navigation drawer, colour mode, header search, the flows that
 * join each list entry to the status ring, table sorting and filtering, the
 * detail drawer and keyboard shortcuts. Every feature here is an
 * enhancement: without this file the sidebar is a plain list of links, the
 * mode follows the system, the search field and table toolbars stay hidden,
 * tables keep their written order, and each finding link jumps to its card
 * further down the page.
 */
(function () {
  'use strict';
  var root = document.documentElement;
  var SVG_NS = 'http://www.w3.org/2000/svg';

  function initMenu() {
    var toggle = document.getElementById('navToggle');
    var menu = document.getElementById('navMenu');
    if (!toggle || !menu) return;
    function setMenu(open) {
      toggle.setAttribute('aria-expanded', String(open));
      menu.setAttribute('data-open', String(open));
    }
    setMenu(false);
    toggle.addEventListener('click', function () {
      setMenu(toggle.getAttribute('aria-expanded') !== 'true');
    });
    menu.addEventListener('click', function (event) {
      if (event.target.closest('a')) setMenu(false);
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        setMenu(false);
        toggle.focus();
      }
    });
  }

  function initMode() {
    var mode = document.getElementById('mode-toggle');
    var state = document.getElementById('mode-state');
    if (!mode || !state) return;
    var order = ['system', 'light', 'dark'];
    var labels = {
      system: state.getAttribute('data-label-system'),
      light: mode.getAttribute('data-label-light'),
      dark: mode.getAttribute('data-label-dark')
    };
    function current() {
      var value = root.getAttribute('data-theme');
      return value === 'light' || value === 'dark' ? value : 'system';
    }
    function store(value) {
      try {
        if (value === 'system') localStorage.removeItem('theme');
        else localStorage.setItem('theme', value);
      } catch (error) { /* Storage can be unavailable. */ }
    }
    function apply(value) {
      if (value === 'system') root.removeAttribute('data-theme');
      else root.setAttribute('data-theme', value);
      store(value);
      state.textContent = labels[value];
      drawFlows();
    }
    state.textContent = labels[current()];
    mode.addEventListener('click', function () {
      apply(order[(order.indexOf(current()) + 1) % order.length]);
    });
  }

  /*
   * The generator injects its own search dialog after this script. The
   * header field hands its query to that dialog, so there is one search
   * implementation and one index. The dialog clears its input when it
   * opens, so the query is written back once it reports itself active.
   * The generator's own floating trigger is detached once the field takes
   * over: a second, hidden search control would still be in the DOM. Its
   * click listener survives detaching, and the dialog's keyboard shortcut
   * is bound on the document, not on the button.
   */
  var trigger = null;

  function handOver(field) {
    var button = trigger;
    var overlay = document.getElementById('ssg-search-overlay');
    var input = document.getElementById('ssg-search-input');
    if (!button || !overlay || !input) return;
    var query = field.value;
    var watch = new MutationObserver(function () {
      if (!overlay.classList.contains('active')) return;
      watch.disconnect();
      input.value = query;
      input.dispatchEvent(new Event('input'));
      field.value = '';
    });
    watch.observe(overlay, { attributes: true, attributeFilter: ['class'] });
    button.click();
  }

  function initSearch() {
    var form = document.querySelector('.cc-search');
    var field = document.getElementById('cc-search-q');
    if (!form || !field) return;
    function ready() {
      var found = document.getElementById('ssg-search-btn');
      if (!found) return false;
      trigger = found;
      if (found.parentNode) found.parentNode.removeChild(found);
      root.classList.add('has-search');
      return true;
    }
    if (!ready()) {
      var seen = new MutationObserver(function () {
        if (ready()) seen.disconnect();
      });
      seen.observe(document.body, { childList: true, subtree: true });
    }
    field.addEventListener('input', function () {
      if (field.value.trim()) handOver(field);
    });
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      handOver(field);
    });
  }

  /* --- flows between the lists and the ring ---------------------------
   * Each flow is drawn in one of the two empty grid columns between a list
   * and the ring, never over text, so contrast tools measure every label
   * against its own solid ground. */
  var map = document.querySelector('.cc-map');

  function sevOf(node) {
    var match = /sev-([a-z]+)/.exec(node.className);
    return match ? match[1] : 'low';
  }

  function curve(x1, y1, x2, y2) {
    var mid = (x1 + x2) / 2;
    return 'M' + x1 + ' ' + y1 + ' C' + mid + ' ' + y1 + ' ' + mid + ' ' + y2 + ' ' + x2 + ' ' + y2;
  }

  function drawGap(svg, nodes, ring, listOnLeft) {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var box = svg.getBoundingClientRect();
    if (!box.width || !box.height) return;
    svg.setAttribute('viewBox', '0 0 ' + box.width + ' ' + box.height);
    var cy = ring.top + ring.height / 2 - box.top;
    nodes.forEach(function (node, i) {
      var r = node.getBoundingClientRect();
      var ny = r.top + r.height / 2 - box.top;
      var ry = cy + (i - (nodes.length - 1) / 2) * ring.height * 0.12;
      var path = document.createElementNS(SVG_NS, 'path');
      path.setAttribute('d', listOnLeft ? curve(0, ny, box.width, ry) : curve(0, ry, box.width, ny));
      path.setAttribute('class', 'cc-flow sev-' + sevOf(node));
      svg.appendChild(path);
    });
  }

  function drawFlows() {
    if (!map) return;
    var dial = map.querySelector('.cc-ring-dial');
    var gapIn = map.querySelector('.cc-flows-in');
    var gapOut = map.querySelector('.cc-flows-out');
    if (!dial || !gapIn || !gapOut) return;
    var ring = dial.getBoundingClientRect();
    drawGap(gapIn, Array.prototype.slice.call(map.querySelectorAll('.cc-list-in .cc-node')), ring, true);
    drawGap(gapOut, Array.prototype.slice.call(map.querySelectorAll('.cc-list-out .cc-node')), ring, false);
  }

  function initFlows() {
    if (!map) return;
    drawFlows();
    if (typeof ResizeObserver === 'function') new ResizeObserver(drawFlows).observe(map);
    else window.addEventListener('resize', drawFlows);
  }

  /* --- sortable tables ----------------------------------------------
   * A header cell with data-sort gets a button. Cells sort by their
   * data-value when present, otherwise by their text. aria-sort sits on
   * the header cell, which is where assistive technology reads it. */
  function cellKey(row, index, numeric) {
    var cell = row.cells[index];
    if (!cell) return numeric ? 0 : '';
    var raw = cell.hasAttribute('data-value') ? cell.getAttribute('data-value') : cell.textContent.trim();
    return numeric ? parseFloat(raw) || 0 : raw.toLowerCase();
  }

  function sortBy(table, th, index) {
    var numeric = th.getAttribute('data-sort') === 'num';
    var dir = th.getAttribute('aria-sort') === 'descending' ? 'ascending' : 'descending';
    if (!numeric && !th.hasAttribute('aria-sort')) dir = 'ascending';
    Array.prototype.forEach.call(table.tHead.rows[0].cells, function (cell) { cell.removeAttribute('aria-sort'); });
    th.setAttribute('aria-sort', dir);
    var body = table.tBodies[0];
    var rows = Array.prototype.slice.call(body.rows);
    rows.sort(function (a, b) {
      var x = cellKey(a, index, numeric);
      var y = cellKey(b, index, numeric);
      var order = x < y ? -1 : x > y ? 1 : 0;
      return dir === 'ascending' ? order : -order;
    });
    rows.forEach(function (row) { body.appendChild(row); });
  }

  /* A heading written without its button gets one here, after the first
   * paint, so the table may move a little. */
  function sortButton(th) {
    var button = document.createElement('button');
    button.type = 'button';
    button.className = 'cc-sort';
    while (th.firstChild) button.appendChild(th.firstChild);
    th.appendChild(button);
    return button;
  }

  function initSort() {
    document.querySelectorAll('table[data-cc-sortable]').forEach(function (table) {
      if (!table.tHead) return;
      Array.prototype.forEach.call(table.tHead.rows[0].cells, function (th, index) {
        if (!th.hasAttribute('data-sort')) return;
        var button = th.querySelector('.cc-sort') || sortButton(th);
        button.disabled = false;
        button.addEventListener('click', function () { sortBy(table, th, index); });
      });
    });
  }

  /* --- table filter: free text plus severity chips -------------------- */
  function initFilter() {
    document.querySelectorAll('[data-cc-toolbar]').forEach(function (bar) {
      var table = document.getElementById(bar.getAttribute('data-cc-toolbar'));
      if (!table) return;
      var field = bar.querySelector('[data-cc-filter]');
      var chips = Array.prototype.slice.call(bar.querySelectorAll('[data-cc-chip]'));
      var result = bar.querySelector('.cc-result');
      var panel = bar.parentNode;
      var empty = panel.querySelector('[data-cc-empty]');
      var clear = panel.querySelector('[data-cc-clear]');
      var region = table.parentNode;
      function apply() {
        var text = field ? field.value.trim().toLowerCase() : '';
        var wanted = chips.filter(function (c) { return c.getAttribute('aria-pressed') === 'true'; })
          .map(function (c) { return c.getAttribute('data-cc-chip'); });
        var shown = 0;
        Array.prototype.forEach.call(table.tBodies[0].rows, function (row) {
          var match = (!text || row.textContent.toLowerCase().indexOf(text) !== -1) &&
            (!wanted.length || wanted.indexOf(row.getAttribute('data-sev')) !== -1);
          row.hidden = !match;
          if (match) shown += 1;
        });
        if (result) {
          var template = shown === 1 ? result.getAttribute('data-one') : result.getAttribute('data-many');
          result.textContent = (template || '').replace('{n}', String(shown));
        }
        if (empty) empty.hidden = shown !== 0;
        region.hidden = shown === 0;
      }
      chips.forEach(function (chip) {
        chip.addEventListener('click', function () {
          chip.setAttribute('aria-pressed', String(chip.getAttribute('aria-pressed') !== 'true'));
          apply();
        });
      });
      if (field) field.addEventListener('input', apply);
      if (clear) {
        clear.addEventListener('click', function () {
          if (field) field.value = '';
          chips.forEach(function (chip) { chip.setAttribute('aria-pressed', 'false'); });
          apply();
          (field || table).focus();
        });
      }
      apply();
    });
  }

  /* --- detail drawer ---------------------------------------------------
   * A link marked data-cc-drawer names an article by its fragment. The
   * drawer shows a copy with its ids suffixed, so the page keeps unique
   * ids, and focus returns to the link when the drawer closes. */
  var drawer = document.getElementById('cc-drawer');
  var opener = null;

  function openDrawer(id, from) {
    var source = document.getElementById(id);
    if (!drawer || !source || typeof drawer.showModal !== 'function') return false;
    var body = drawer.querySelector('.cc-drawer-body');
    var copy = source.cloneNode(true);
    copy.removeAttribute('id');
    copy.querySelectorAll('[id]').forEach(function (el) { el.id = el.id + '-drawer'; });
    var labelled = copy.getAttribute('aria-labelledby');
    if (labelled) copy.setAttribute('aria-labelledby', labelled + '-drawer');
    body.replaceChildren(copy);
    var idLabel = copy.querySelector('.cc-detail-id');
    var title = drawer.querySelector('.cc-drawer-title');
    if (idLabel && title) title.textContent = idLabel.textContent;
    opener = from || null;
    document.querySelectorAll('tr.is-current').forEach(function (row) { row.classList.remove('is-current'); });
    if (from && from.closest('tr')) from.closest('tr').classList.add('is-current');
    if (!drawer.open) drawer.showModal();
    return true;
  }

  function initDrawer() {
    if (!drawer || typeof drawer.showModal !== 'function') return;
    root.classList.add('has-drawer');
    document.addEventListener('click', function (event) {
      var link = event.target.closest('a[data-cc-drawer]');
      if (!link) return;
      var id = link.getAttribute('href').slice(1);
      if (openDrawer(id, link)) {
        event.preventDefault();
        history.replaceState(null, '', '#' + id);
      }
    });
    drawer.addEventListener('close', function () {
      history.replaceState(null, '', location.pathname + location.search);
      if (opener) opener.focus();
    });
    var hash = location.hash.slice(1);
    if (hash && document.querySelector('a[data-cc-drawer][href="#' + hash + '"]')) {
      openDrawer(hash, document.querySelector('a[data-cc-drawer][href="#' + hash + '"]'));
    }
  }

  /* Dialogs close on their close button and on a click on the backdrop. */
  function initDialogs() {
    document.querySelectorAll('dialog').forEach(function (dialog) {
      dialog.addEventListener('click', function (event) {
        if (event.target.closest('[data-cc-close]') || event.target === dialog) dialog.close();
      });
    });
  }

  /* --- keyboard shortcuts -----------------------------------------------
   * Cmd/Ctrl+K belongs to the generator's search dialog. The single-key
   * shortcuts here can be turned off (WCAG 2.1.4) from the shortcut list,
   * and never fire while a field, a select or a dialog has focus. */
  var keys = document.getElementById('cc-keys');
  var single = document.getElementById('cc-keys-single');
  var pendingG = 0;

  function singleOn() {
    try { return localStorage.getItem('cc-single-keys') !== 'off'; } catch (error) { return true; }
  }

  function moveRow(step) {
    var links = Array.prototype.slice.call(document.querySelectorAll('.cc-grid tbody tr:not([hidden]) .cc-row-link'));
    if (!links.length) return;
    var at = links.indexOf(document.activeElement);
    var next = at === -1 ? (step > 0 ? 0 : links.length - 1) : Math.min(links.length - 1, Math.max(0, at + step));
    links[next].focus();
  }

  function typing(target) {
    return target.closest('input, textarea, select, [contenteditable="true"], dialog');
  }

  function onKey(event) {
    if (event.metaKey || event.ctrlKey || event.altKey || typing(event.target) || !singleOn()) return;
    var key = event.key.toLowerCase();
    if (pendingG && Date.now() - pendingG < 1200) {
      pendingG = 0;
      var target = document.querySelector('.cc-side [data-cc-key="' + key + '"]');
      if (target) { event.preventDefault(); location.href = target.href; }
      return;
    }
    if (key === 'g') { pendingG = Date.now(); return; }
    if (event.key === '?' && keys) { event.preventDefault(); keys.showModal(); return; }
    if (key === '/') {
      var field = document.getElementById('cc-search-q');
      if (field && root.classList.contains('has-search')) { event.preventDefault(); field.focus(); }
      return;
    }
    if (key === 'j') { event.preventDefault(); moveRow(1); }
    if (key === 'k') { event.preventDefault(); moveRow(-1); }
  }

  function initKeys() {
    var button = document.querySelector('[data-cc-keys]');
    if (!keys || typeof keys.showModal !== 'function') {
      if (button) button.hidden = true;
      return;
    }
    if (button) button.addEventListener('click', function () { keys.showModal(); });
    if (single) {
      single.checked = singleOn();
      single.addEventListener('change', function () {
        try { localStorage.setItem('cc-single-keys', single.checked ? 'on' : 'off'); } catch (error) { /* Storage can be unavailable. */ }
      });
    }
    document.addEventListener('keydown', onKey);
  }

  initMenu();
  initMode();
  initSearch();
  initFlows();
  initSort();
  initFilter();
  initDialogs();
  initDrawer();
  initKeys();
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
