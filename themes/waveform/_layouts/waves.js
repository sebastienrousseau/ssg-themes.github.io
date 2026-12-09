/*!
 * Waveform wave regions: a live sine-wave canvas in every
 * `figure[data-wave]`, drawn with the 2D canvas API alone.
 *
 * The gallery's rule for animation regions:
 *   - text never sits on a canvas: the figure is its own opaque stage
 *     and its caption sits below it, on the page ground;
 *   - motion that lasts longer than five seconds has a pause control
 *     (WCAG 2.2.2), a real button whose visible text names its action;
 *   - prefers-reduced-motion: the region draws one still frame and
 *     waits for the visitor to press Play;
 *   - off-screen regions stop drawing.
 * The colours are the stylesheet's --wave-1..3 tokens, read again when
 * the colour mode changes. SPDX-License-Identifier: MIT
 */
(function () {
  'use strict';

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var TAU = Math.PI * 2;

  function number(el, name, fallback) {
    var value = parseFloat(el.getAttribute('data-' + name));
    return isFinite(value) ? value : fallback;
  }

  function readColours(figure) {
    var style = getComputedStyle(figure);
    return [1, 2, 3].map(function (i) {
      return style.getPropertyValue('--wave-' + i).trim() || 'currentColor';
    });
  }

  function fit(region) {
    var canvas = region.canvas;
    var ratio = Math.min(window.devicePixelRatio || 1, 2);
    var box = canvas.getBoundingClientRect();
    canvas.width = Math.max(1, Math.round(box.width * ratio));
    canvas.height = Math.max(1, Math.round(box.height * ratio));
    region.ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    region.width = box.width;
    region.height = box.height;
  }

  function drawLayer(region, i) {
    var ctx = region.ctx;
    var amp = region.amplitude * (1 - i * 0.22);
    var shift = region.phase * (1 + i * 0.35) + i * 1.3;
    var mid = region.height / 2;
    ctx.beginPath();
    for (var x = 0; x <= region.width; x += 4) {
      var y = mid + amp * Math.sin((x / region.wavelength) * TAU + shift);
      if (x === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    }
    ctx.strokeStyle = region.colours[i % region.colours.length];
    ctx.lineWidth = 2.5;
    ctx.stroke();
  }

  function draw(region) {
    region.ctx.clearRect(0, 0, region.width, region.height);
    for (var i = 0; i < region.layers; i++) drawLayer(region, i);
  }

  function frame(region) {
    region.frameId = 0;
    if (!region.playing || !region.visible) return;
    region.phase += region.speed;
    draw(region);
    region.frameId = window.requestAnimationFrame(function () { frame(region); });
  }

  function setPlaying(region, playing) {
    region.playing = playing;
    region.button.textContent = playing ? region.labels.pause : region.labels.play;
    if (playing && !region.frameId) frame(region);
  }

  function makeButton(region) {
    var button = document.createElement('button');
    button.type = 'button';
    button.className = 'button button-quiet wave-toggle';
    button.addEventListener('click', function () {
      setPlaying(region, !region.playing);
    });
    region.figure.appendChild(button);
    return button;
  }

  function makeRegion(figure) {
    var canvas = figure.querySelector('canvas');
    if (!canvas || !canvas.getContext) return null;
    var region = {
      figure: figure,
      canvas: canvas,
      ctx: canvas.getContext('2d'),
      amplitude: number(figure, 'amplitude', 28),
      wavelength: number(figure, 'wavelength', 160),
      speed: number(figure, 'speed', 0.03),
      layers: Math.min(3, Math.max(1, number(figure, 'layers', 2))),
      labels: {
        pause: figure.getAttribute('data-label-pause') || 'Pause animation',
        play: figure.getAttribute('data-label-play') || 'Play animation'
      },
      phase: 0,
      visible: true,
      playing: false,
      frameId: 0
    };
    region.colours = readColours(figure);
    region.button = makeButton(region);
    return region;
  }

  function watch(regions) {
    if ('IntersectionObserver' in window) {
      var seen = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          var region = entry.target.waveRegion;
          region.visible = entry.isIntersecting;
          if (region.visible && region.playing && !region.frameId) frame(region);
        });
      });
      regions.forEach(function (r) { r.figure.waveRegion = r; seen.observe(r.figure); });
    }
    function repaint() {
      regions.forEach(function (r) { fit(r); r.colours = readColours(r.figure); draw(r); });
    }
    window.addEventListener('resize', repaint);
    new MutationObserver(repaint).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', repaint);
    reduce.addEventListener('change', function () {
      if (reduce.matches) regions.forEach(function (r) { setPlaying(r, false); });
    });
  }

  var regions = [];
  var figures = document.querySelectorAll('figure[data-wave]');
  for (var i = 0; i < figures.length; i++) {
    var region = makeRegion(figures[i]);
    if (!region) continue;
    fit(region);
    draw(region);
    setPlaying(region, !reduce.matches);
    regions.push(region);
  }
  if (regions.length) watch(regions);
})();
