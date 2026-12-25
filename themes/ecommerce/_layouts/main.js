(function () {
  'use strict';
  var root = document.documentElement;
  var toggle = document.getElementById('navToggle');
  var menu = document.getElementById('navMenu');
  var mode = document.getElementById('mode-toggle');
  var state = document.getElementById('mode-state');

  function setMenu(open) {
    if (!toggle || !menu) return;
    toggle.setAttribute('aria-expanded', String(open));
    menu.setAttribute('data-open', String(open));
  }

  if (toggle && menu) {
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
    document.addEventListener('click', function (event) {
      if (!menu.contains(event.target) && !toggle.contains(event.target)) setMenu(false);
    });
  }

  if (mode && state) {
    var order = ['system', 'light', 'dark'];
    var labels = { system: 'System', light: mode.dataset.labelLight, dark: mode.dataset.labelDark };
    function current() {
      var value = root.getAttribute('data-theme');
      return value === 'light' || value === 'dark' ? value : 'system';
    }
    function apply(value) {
      if (value === 'system') {
        root.removeAttribute('data-theme');
        try { localStorage.removeItem('theme'); } catch (error) { /* no-op */ }
      } else {
        root.setAttribute('data-theme', value);
        try { localStorage.setItem('theme', value); } catch (error) { /* no-op */ }
      }
      state.textContent = labels[value];
    }
    state.textContent = labels[current()];
    mode.addEventListener('click', function () {
      apply(order[(order.indexOf(current()) + 1) % order.length]);
    });
  }

  /*
   * SSG adds its search widget after the theme script. Adopt the trigger into
   * the navigation row so it cannot cover adjacent controls or focused page
   * content. On compact layouts it becomes the final control in the disclosed
   * mobile menu instead of floating above the document.
   */
  if (menu && typeof MutationObserver === 'function') {
    var searchObserver;
    function placeSearch() {
      var button = document.getElementById('ssg-search-btn');
      if (!button) return false;
      if (button.parentNode !== menu) menu.appendChild(button);
      button.style.position = 'static';
      button.style.inset = 'auto';
      button.style.boxShadow = 'none';
      return true;
    }
    if (!placeSearch()) {
      searchObserver = new MutationObserver(function () {
        if (placeSearch()) searchObserver.disconnect();
      });
      searchObserver.observe(document.body, { childList: true, subtree: true });
    }
  }

  /* Mark the current help page in the help sidebar. */
  var here = location.pathname.replace(/index\.html$/, '');
  document.querySelectorAll('.help-nav a').forEach(function (link) {
    if (new URL(link.href).pathname === here) link.setAttribute('aria-current', 'page');
  });

  /*
   * Collection: CSS does the filtering. The script only counts what is left
   * visible, names the count in the results heading and shows the empty
   * state when nothing matches.
   */
  var collection = document.querySelector('.collection');
  var results = document.querySelector('[data-results]');
  function countVisible() {
    var cards = collection.querySelectorAll('.product-card');
    var shown = 0;
    cards.forEach(function (card) { if (card.offsetParent !== null) shown += 1; });
    var label = shown === 1 ? results.dataset.labelOne : results.dataset.labelMany;
    results.textContent = label.replace('{n}', String(shown));
    collection.setAttribute('data-empty', String(shown === 0));
  }
  if (collection && results) {
    var form = collection.querySelector('.facets');
    var later = function () { window.requestAnimationFrame(countVisible); };
    form.addEventListener('change', later);
    form.addEventListener('submit', function (event) { event.preventDefault(); later(); });
    form.addEventListener('reset', function () { window.setTimeout(countVisible, 0); });
    /* The filters already apply as they change, so "Show results" only
       takes the reader to them. The form's method is "dialog", so without
       this script submitting it changes nothing and loses no choice. */
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      results.setAttribute('tabindex', '-1');
      results.focus();
    });
    window.addEventListener('hashchange', later);
    countVisible();
  }

  /*
   * Demo basket. Lines live in this browser's localStorage under one key per
   * currency, so the English (GBP) and French (EUR) editions never mix. No
   * data leaves the page and there is no checkout.
   */
  var basket = document.getElementById('basket');
  if (!basket) return;
  var lines = basket.querySelector('[data-basket-lines]');
  var empty = basket.querySelector('[data-basket-empty]');
  var foot = basket.querySelector('[data-basket-foot]');
  var subtotal = basket.querySelector('[data-basket-subtotal]');
  var status = basket.querySelector('[data-basket-status]');
  var currency = basket.dataset.currency || 'GBP';
  var key = 'ecommerce-basket-' + currency;
  var money = new Intl.NumberFormat(basket.dataset.locale || 'en-GB', { style: 'currency', currency: currency });

  function read() {
    try { return JSON.parse(localStorage.getItem(key)) || []; } catch (error) { return []; }
  }
  function save(items) {
    try { localStorage.setItem(key, JSON.stringify(items)); } catch (error) { /* no-op */ }
  }
  function button(text, label, onClick, cls) {
    var el = document.createElement('button');
    el.type = 'button';
    el.textContent = text;
    el.setAttribute('aria-label', label);
    if (cls) el.className = cls;
    el.addEventListener('click', onClick);
    return el;
  }
  function change(index, delta) {
    var items = read();
    items[index].qty = Math.max(0, Math.min(9, items[index].qty + delta));
    if (items[index].qty === 0) items.splice(index, 1);
    save(items);
    render();
  }
  function lineItem(item, index) {
    var li = document.createElement('li');
    li.className = 'basket-line';
    var img = document.createElement('img');
    img.src = item.image; img.alt = ''; img.width = 72; img.height = 72;
    var link = document.createElement('a');
    link.href = item.href; link.textContent = item.name;
    var variant = document.createElement('span');
    variant.className = 'variant';
    variant.textContent = item.option + ' · ' + money.format(item.price * item.qty);
    var controls = document.createElement('span');
    controls.className = 'line-controls';
    var qty = document.createElement('output');
    qty.textContent = String(item.qty);
    controls.append(
      button('−', basket.dataset.labelLess + ': ' + item.name, function () { change(index, -1); }),
      qty,
      button('+', basket.dataset.labelMore + ': ' + item.name, function () { change(index, 1); }),
      button(basket.dataset.labelRemove, basket.dataset.labelRemove + ': ' + item.name, function () { change(index, -item.qty); }, 'remove')
    );
    li.append(img, link, variant, controls);
    return li;
  }
  function render() {
    var items = read();
    var count = 0;
    var total = 0;
    lines.replaceChildren();
    items.forEach(function (item, index) {
      count += item.qty;
      total += item.qty * item.price;
      lines.append(lineItem(item, index));
    });
    empty.hidden = items.length > 0;
    foot.hidden = items.length === 0;
    subtotal.textContent = money.format(total);
    var countText = count === 1 ? basket.dataset.labelCountOne : basket.dataset.labelCountMany.replace('{n}', String(count));
    document.querySelectorAll('[data-basket-count]').forEach(function (el) { el.textContent = String(count); });
    document.querySelectorAll('[data-basket-count-label]').forEach(function (el) { el.textContent = countText; });
  }
  function add(product, option, qty) {
    var items = read();
    var id = product.dataset.productId + '|' + option;
    var found = items.filter(function (item) { return item.id === id; })[0];
    if (found) found.qty = Math.min(9, found.qty + qty);
    else items.push({
      id: id,
      name: product.dataset.productName,
      option: option,
      price: Number(product.dataset.productPrice),
      image: product.dataset.productImage,
      href: product.dataset.productHref,
      qty: qty
    });
    save(items);
    render();
  }

  var buyForm = document.querySelector('[data-buy-form]');
  var product = document.querySelector('.product[data-product-id]');
  if (buyForm && product) {
    buyForm.addEventListener('submit', function (event) {
      event.preventDefault();
      var data = new FormData(buyForm);
      var qty = Math.max(1, Math.min(9, parseInt(data.get('quantity'), 10) || 1));
      add(product, String(data.get('option')), qty);
      status.textContent = basket.dataset.labelAdded.replace('{name}', product.dataset.productName);
      if (typeof basket.showPopover === 'function') basket.showPopover();
    });
  }
  window.addEventListener('storage', function (event) { if (event.key === key) render(); });
  render();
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
