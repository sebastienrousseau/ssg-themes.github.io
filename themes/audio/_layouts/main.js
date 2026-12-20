/*!
 * Audio theme runtime: the menu, the colour-scheme control and the sample
 * player. Same origin, no dependencies, and every part is an enhancement:
 * without script the links show as a row, the scheme follows the system
 * and the track lists stay plain lists.
 */
(function () {
  'use strict';

  function ready(fn) {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', fn, { once: true });
    } else {
      fn();
    }
  }

  /* The generator's search button lands at the end of <body> on older
     versions; move it into the slot in the bar. */
  function placeSearch() {
    var slot = document.querySelector('[data-ssg-search]');
    var button = document.getElementById('ssg-search-btn');
    if (slot && button) slot.replaceWith(button);
  }

  /* ---------------------------------------------------------------- menu */
  function menu() {
    var toggle = document.getElementById('navToggle');
    var nav = document.getElementById('site-nav');
    if (!toggle || !nav) return;
    var wide = window.matchMedia('(min-width: 60em)');

    function set(open) {
      toggle.setAttribute('aria-expanded', String(open));
      nav.setAttribute('data-open', String(open));
    }
    set(false);

    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') !== 'true';
      set(open);
      if (open) {
        var first = nav.querySelector('a');
        if (first) first.focus();
      }
    });

    /* Escape closes the sheet and hands focus back to the button. */
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        set(false);
        toggle.focus();
      }
    });

    /* Tabbing past the last link, or clicking outside, closes it. */
    nav.addEventListener('focusout', function (event) {
      if (wide.matches) return;
      var next = event.relatedTarget;
      if (next && !nav.contains(next) && next !== toggle) set(false);
    });
    document.addEventListener('click', function (event) {
      if (toggle.getAttribute('aria-expanded') !== 'true') return;
      if (!nav.contains(event.target) && !toggle.contains(event.target)) set(false);
    });

    if (typeof wide.addEventListener === 'function') {
      wide.addEventListener('change', function () { set(false); });
    }
  }

  /* --------------------------------------- colour scheme: system/light/dark */
  function scheme() {
    var root = document.documentElement;
    var mode = document.getElementById('mode-toggle');
    var state = document.getElementById('mode-state');
    if (!mode || !state) return;
    var order = ['system', 'light', 'dark'];
    var labels = {
      system: state.getAttribute('data-label-system') || state.textContent.trim(),
      light: mode.getAttribute('data-label-light') || 'Light',
      dark: mode.getAttribute('data-label-dark') || 'Dark'
    };
    function current() {
      var set = root.getAttribute('data-theme');
      return set === 'light' || set === 'dark' ? set : 'system';
    }
    function apply(next) {
      try {
        if (next === 'system') localStorage.removeItem('theme');
        else localStorage.setItem('theme', next);
      } catch (e) { /* storage blocked: this page only */ }
      if (next === 'system') root.removeAttribute('data-theme');
      else root.setAttribute('data-theme', next);
      state.textContent = labels[next];
    }
    state.textContent = labels[current()];
    mode.addEventListener('click', function () {
      apply(order[(order.indexOf(current()) + 1) % order.length]);
    });
  }

  /* --------------------------------------------------------- sample player */
  /* Each [data-player] holds an ordered list of .track items with a
     data-length in seconds. Script adds a preview button per track and a
     deck with the title, a waveform and the time. The previews are silent:
     the theme ships no audio, and the deck says so. A real site wires its
     own <audio> source into the same buttons. */
  var SVG = 'http://www.w3.org/2000/svg';

  function waveform(bars) {
    var svg = document.createElementNS(SVG, 'svg');
    svg.setAttribute('class', 'wave');
    svg.setAttribute('viewBox', '0 0 ' + bars * 4 + ' 40');
    svg.setAttribute('preserveAspectRatio', 'none');
    svg.setAttribute('aria-hidden', 'true');
    svg.setAttribute('focusable', 'false');
    var base = document.createElementNS(SVG, 'g');
    var played = document.createElementNS(SVG, 'g');
    played.setAttribute('class', 'wave-played');
    var clip = document.createElementNS(SVG, 'clipPath');
    var id = 'wave-clip-' + Math.random().toString(36).slice(2, 8);
    clip.setAttribute('id', id);
    var clipRect = document.createElementNS(SVG, 'rect');
    clipRect.setAttribute('x', '0');
    clipRect.setAttribute('y', '0');
    clipRect.setAttribute('height', '40');
    clipRect.setAttribute('width', '0');
    clip.appendChild(clipRect);
    played.setAttribute('clip-path', 'url(#' + id + ')');
    for (var i = 0; i < bars; i++) {
      /* A fixed, musical-looking envelope: no randomness, so every visit
         draws the same shape. */
      var h = 6 + Math.round(30 * Math.abs(Math.sin(i * 0.37) * Math.cos(i * 0.11 + 0.6)));
      [base, played].forEach(function (group) {
        var r = document.createElementNS(SVG, 'rect');
        r.setAttribute('x', String(i * 4));
        r.setAttribute('y', String((40 - h) / 2));
        r.setAttribute('width', '2.4');
        r.setAttribute('height', String(h));
        r.setAttribute('rx', '1.2');
        r.setAttribute('fill', 'currentColor');
        group.appendChild(r);
      });
    }
    svg.appendChild(clip);
    svg.appendChild(base);
    svg.appendChild(played);
    return { svg: svg, clip: clipRect, width: bars * 4 };
  }

  function clock(s) {
    s = Math.max(0, Math.round(s));
    return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
  }

  function player(box) {
    var tracks = Array.prototype.slice.call(box.querySelectorAll('.track[data-length]'));
    if (!tracks.length) return;
    var text = {
      play: box.getAttribute('data-label-play') || 'Play',
      pause: box.getAttribute('data-label-pause') || 'Pause',
      preview: box.getAttribute('data-label-preview') || 'Preview',
      idle: box.getAttribute('data-label-idle') || 'Choose a track',
      silent: box.getAttribute('data-label-silent') || 'Silent sample preview'
    };
    box.classList.add('has-player');

    var deck = document.createElement('div');
    deck.className = 'deck';
    var row = document.createElement('div');
    row.className = 'deck-row';
    var now = document.createElement('p');
    now.className = 'deck-now';
    now.setAttribute('aria-live', 'polite');
    now.textContent = text.idle;
    var time = document.createElement('p');
    time.className = 'deck-time';
    time.textContent = '0:00';
    row.appendChild(now);
    row.appendChild(time);
    var wave = waveform(96);
    deck.appendChild(row);
    deck.appendChild(wave.svg);
    box.appendChild(deck);

    var active = null;
    var position = 0;
    var timer = null;

    function length(track) { return Number(track.getAttribute('data-length')) || 0; }
    function title(track) {
      var t = track.querySelector('.track-title');
      return t ? t.firstChild.textContent.trim() : '';
    }
    function draw() {
      if (!active) return;
      var total = length(active);
      wave.clip.setAttribute('width', String(total ? (position / total) * wave.width : 0));
      time.textContent = clock(position) + ' / ' + clock(total);
    }
    function stop() {
      window.clearInterval(timer);
      timer = null;
      if (!active) return;
      var b = active.querySelector('.track-play');
      b.setAttribute('aria-pressed', 'false');
      b.firstChild.textContent = text.play;
      active.classList.remove('is-playing');
    }
    function start(track) {
      if (active !== track) {
        stop();
        active = track;
        position = 0;
      }
      var b = track.querySelector('.track-play');
      b.setAttribute('aria-pressed', 'true');
      b.firstChild.textContent = text.pause;
      track.classList.add('is-playing');
      now.textContent = title(track) + ' · ' + text.silent;
      draw();
      timer = window.setInterval(function () {
        position += 1;
        if (position >= length(track)) {
          position = length(track);
          draw();
          stop();
          var next = tracks[tracks.indexOf(track) + 1];
          if (next) start(next);
          return;
        }
        draw();
      }, 1000);
    }

    tracks.forEach(function (track) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'track-play';
      b.setAttribute('aria-pressed', 'false');
      b.appendChild(document.createTextNode(text.play));
      var name = document.createElement('span');
      name.className = 'visually-hidden';
      name.textContent = ' ' + text.preview + ': ' + title(track);
      b.appendChild(name);
      var eq = document.createElement('span');
      eq.className = 'eq';
      eq.setAttribute('aria-hidden', 'true');
      eq.innerHTML = '<i></i><i></i><i></i>';
      track.insertBefore(eq, track.querySelector('.track-len'));
      track.appendChild(b);
      b.addEventListener('click', function () {
        if (active === track && timer) stop();
        else start(track);
      });
    });
  }

  ready(function () {
    placeSearch();
    menu();
    scheme();
    Array.prototype.forEach.call(document.querySelectorAll('[data-player]'), player);
  });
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
