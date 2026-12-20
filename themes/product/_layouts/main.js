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
    var labels = { system: state.getAttribute('data-label-system') || 'System', light: mode.dataset.labelLight, dark: mode.dataset.labelDark };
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
   * Highlights: as each caption reaches the middle of the viewport, name its
   * part on the sticky stage so CSS can bring that part forward. Without
   * script, or without IntersectionObserver, the whole bike stays lit and
   * every caption is plain text, so nothing is lost.
   */
  var stage = document.getElementById('storyStage');
  if (stage && 'IntersectionObserver' in window) {
    var steps = document.querySelectorAll('.story-step[data-part]');
    var storyObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) stage.setAttribute('data-part', entry.target.getAttribute('data-part'));
      });
    }, { rootMargin: '-45% 0px -45% 0px' });
    steps.forEach(function (step) { storyObserver.observe(step); });
  }

  /*
   * Finish picker: the colour change itself is CSS (`:has()` on the checked
   * radio). Script only carries the choice to the buy page, which preselects
   * it from `?finish=`.
   */
  var picker = document.querySelector('.finish-picker');
  if (picker) {
    picker.addEventListener('change', function (event) {
      var value = event.target && event.target.value;
      if (!value) return;
      document.querySelectorAll('.hero a.button-primary, .closing a.button-primary').forEach(function (link) {
        var url = new URL(link.href, location.href);
        url.searchParams.set('finish', value);
        link.href = url.pathname + url.search;
      });
    });
  }
  var buyForm = document.querySelector('.buy-form');
  if (buyForm) {
    var wanted = new URLSearchParams(location.search).get('finish');
    var match = wanted && buyForm.querySelector('input[name="finish"][value="' + wanted.replace(/[^a-z]/g, '') + '"]');
    if (match) match.checked = true;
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
})();
