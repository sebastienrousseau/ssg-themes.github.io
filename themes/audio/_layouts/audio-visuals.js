/*!
 * Audio visuals: live waveforms drawn by the vendored wave renderer
 * (wave-engine.js; see LICENSES/wave-engine.txt) and a frequency
 * spectrum measured from a real signal with a Fourier transform.
 *
 * Regions, all opt-in from markup:
 *   figure[data-wave]      layered waves; data-sync="demo" lets the demo
 *                          signal drive them through syncToAudio()
 *   figure[data-bars]      a spectrum of the demo signal
 *   figure[data-analyser]  both, plus an optional microphone source
 *                          (AudioSync from audio-sync.js)
 *
 * Rules every region follows:
 *   - text never sits on a canvas; labels and captions sit beside it;
 *   - without script, or until it plays, the inline SVG still shows;
 *   - prefers-reduced-motion: nothing moves until the visitor presses
 *     Play; motion longer than five seconds always has a Pause button;
 *   - a region off screen stops drawing (IntersectionObserver);
 *   - only transform-free canvas drawing, capped at two device pixels.
 * SPDX-License-Identifier: MIT
 */
(function () {
  'use strict';

  if (typeof window.SineWaveGenerator !== 'function') return;

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var FS = 16000;
  var N = 1024;
  var TAU = Math.PI * 2;
  var BEAT = 0.5; /* 120 beats a minute */
  var CHORDS = [
    [220, 277.18, 329.63],
    [185, 220, 277.18],
    [146.83, 185, 220],
    [164.81, 207.65, 246.94]
  ];

  /* ---- Demo signal: synthesised here, measured with a real FFT ---- */

  function fft(re, im) {
    var n = re.length;
    for (var i = 1, j = 0; i < n; i++) {
      var bit = n >> 1;
      for (; j & bit; bit >>= 1) j ^= bit;
      j ^= bit;
      if (i < j) {
        var t = re[i]; re[i] = re[j]; re[j] = t;
        t = im[i]; im[i] = im[j]; im[j] = t;
      }
    }
    for (var len = 2; len <= n; len <<= 1) butterflies(re, im, len);
  }

  function butterflies(re, im, len) {
    var ang = -TAU / len;
    var wr = Math.cos(ang);
    var wi = Math.sin(ang);
    for (var i = 0; i < re.length; i += len) {
      var cr = 1;
      var ci = 0;
      for (var k = 0; k < len / 2; k++) {
        var a = i + k;
        var b = a + len / 2;
        var tr = re[b] * cr - im[b] * ci;
        var ti = re[b] * ci + im[b] * cr;
        re[b] = re[a] - tr; im[b] = im[a] - ti;
        re[a] += tr; im[a] += ti;
        var next = cr * wr - ci * wi;
        ci = cr * wi + ci * wr;
        cr = next;
      }
    }
  }

  function sample(t, chord, noise) {
    var s = 0;
    for (var c = 0; c < chord.length; c++) {
      for (var h = 1; h <= 3; h++) s += (0.22 / h) * Math.sin(TAU * chord[c] * h * t);
    }
    var kick = t % BEAT;
    s += 0.6 * Math.exp(-kick * 14) * Math.sin(TAU * (48 + 70 * Math.exp(-kick * 30)) * kick);
    var hat = (t + BEAT / 2) % BEAT;
    return s + (0.02 + 0.3 * Math.exp(-hat * 20)) * noise;
  }

  function DemoSignal() {
    this.re = new Float32Array(N);
    this.im = new Float32Array(N);
    this.levels = new Float32Array(N / 2);
    this.binHz = FS / N;
    this.stamp = -1;
    this.beatIndex = -1;
    this.metrics = { energy: 0, bass: 0, mid: 0, treble: 0, beat: false, bpm: 120 };
  }

  DemoSignal.prototype.update = function (ms) {
    if (ms === this.stamp) return this.metrics;
    this.stamp = ms;
    var t0 = ms / 1000;
    var chord = CHORDS[Math.floor(t0 / (BEAT * 4)) % CHORDS.length];
    var last = 0;
    for (var n = 0; n < N; n++) {
      var white = Math.random() - 0.5;
      var hann = 0.5 - 0.5 * Math.cos((TAU * n) / (N - 1));
      this.re[n] = sample(t0 + n / FS, chord, white - last) * hann;
      this.im[n] = 0;
      last = white;
    }
    fft(this.re, this.im);
    for (var k = 0; k < N / 2; k++) {
      var mag = (Math.sqrt(this.re[k] * this.re[k] + this.im[k] * this.im[k]) * 4) / N;
      this.levels[k] = clamp((20 * Math.log10(mag + 1e-6) + 60) / 57);
    }
    var beatIndex = Math.floor(t0 / BEAT);
    this.metrics = bandMetrics(this.levels, this.binHz, beatIndex !== this.beatIndex);
    this.beatIndex = beatIndex;
    return this.metrics;
  };

  function clamp(v) {
    return v < 0 ? 0 : v > 1 ? 1 : v;
  }

  function bandMean(levels, binHz, from, to) {
    var a = Math.max(1, Math.floor(from / binHz));
    var b = Math.min(levels.length, Math.ceil(to / binHz));
    var sum = 0;
    for (var i = a; i < b; i++) sum += levels[i];
    return b > a ? sum / (b - a) : 0;
  }

  function bandMetrics(levels, binHz, beat) {
    var bass = bandMean(levels, binHz, 30, 250);
    var mid = bandMean(levels, binHz, 250, 2000);
    var treble = bandMean(levels, binHz, 2000, 8000);
    return { energy: (bass + mid + treble) / 3, bass: bass, mid: mid, treble: treble, beat: beat, bpm: 120 };
  }

  /* A microphone, through the library's AudioSync. audio-sync.js declares
     the class at the top level of a classic script, so it is a global
     binding rather than a property of window. */
  function MicSignal(sync) {
    this.sync = sync;
    this.binHz = sync.audioContext.sampleRate / sync.fftSize;
    this.levels = new Float32Array(sync.frequencyData.length);
    this.stamp = -1;
    this.metrics = sync.getMetrics();
  }

  MicSignal.prototype.update = function (ms) {
    if (ms === this.stamp) return this.metrics;
    this.stamp = ms;
    this.metrics = this.sync.update(ms);
    var data = this.sync.frequencyData;
    if (data) for (var i = 0; i < data.length; i++) this.levels[i] = data[i] / 255;
    return this.metrics;
  };

  /* ---- Drawing ---- */

  function colours(figure) {
    var style = getComputedStyle(figure);
    return [1, 2, 3, 4].map(function (i) {
      return style.getPropertyValue('--wave-' + i).trim() || '#8cc6ff';
    });
  }

  /* data-amplitude is a share of the stage height, so a wave fits the
     same way on a phone and a wide screen; scale() re-applies it. */
  function makeGenerator(canvas, figure, palette) {
    var layers = Math.max(1, Math.min(3, parseInt(figure.getAttribute('data-layers'), 10) || 3));
    var speed = parseFloat(figure.getAttribute('data-speed')) || 0.004;
    var waves = [];
    for (var i = 0; i < layers; i++) {
      waves.push({ amplitude: 1, speed: speed * (1 + i * 0.45), phase: i * 1.9, segmentLength: 6, strokeStyle: palette[i] });
    }
    return new window.SineWaveGenerator({ el: canvas, waves: waves, maxPixelRatio: 2, respectReducedMotion: false });
  }

  function scale(r) {
    if (!r.generator) return;
    var share = parseFloat(r.figure.getAttribute('data-amplitude')) || 0.16;
    var height = r.generator.el.getBoundingClientRect().height || 100;
    if (r.synced) r.generator.unsyncAudio();
    r.generator.waves.forEach(function (wave, i) { wave.amplitude = share * height * (1 - i * 0.24); });
    if (r.synced) r.generator.syncToAudio(proxyFor(r));
  }

  function Bars(canvas, count, palette) {
    this.canvas = canvas;
    this.ctx = canvas.getContext('2d');
    this.count = count;
    this.heights = new Float32Array(count);
    this.palette = palette;
    this.fit();
  }

  Bars.prototype.fit = function () {
    var ratio = Math.min(window.devicePixelRatio || 1, 2);
    var box = this.canvas.getBoundingClientRect();
    this.width = Math.max(1, box.width);
    this.height = Math.max(1, box.height);
    this.canvas.width = Math.round(this.width * ratio);
    this.canvas.height = Math.round(this.height * ratio);
    this.ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    var fill = this.ctx.createLinearGradient(0, this.height, 0, 0);
    fill.addColorStop(0, this.palette[2]);
    fill.addColorStop(0.6, this.palette[0]);
    fill.addColorStop(1, this.palette[1]);
    this.fill = fill;
  };

  /* Log-spaced bands from 40 Hz to 8 kHz; each bar falls back slowly. */
  Bars.prototype.draw = function (source) {
    var ctx = this.ctx;
    var w = this.width / this.count;
    var span = Math.log(8000 / 40);
    ctx.clearRect(0, 0, this.width, this.height);
    ctx.fillStyle = this.fill;
    for (var b = 0; b < this.count; b++) {
      var f0 = 40 * Math.exp((span * b) / this.count);
      var f1 = 40 * Math.exp((span * (b + 1)) / this.count);
      var v = peak(source.levels, source.binHz, f0, f1);
      this.heights[b] = Math.max(v, this.heights[b] - 0.025);
      var h = Math.max(2, this.heights[b] * this.height);
      ctx.fillRect(b * w + 1, this.height - h, Math.max(1, w - 3), h);
    }
  };

  function peak(levels, binHz, f0, f1) {
    var a = Math.floor(f0 / binHz);
    var b = Math.max(a + 1, Math.ceil(f1 / binHz));
    var v = 0;
    for (var i = a; i < b && i < levels.length; i++) if (levels[i] > v) v = levels[i];
    return v;
  }

  /* ---- Regions ---- */

  var demo = new DemoSignal();
  var regions = [];
  var loopId = 0;

  function loop(ms) {
    loopId = 0;
    var any = false;
    regions.forEach(function (r) {
      if (!r.bars || !r.playing || !r.visible) return;
      r.source.update(ms);
      r.bars.draw(r.source);
      any = true;
    });
    if (any) loopId = window.requestAnimationFrame(loop);
  }

  function kick() {
    if (!loopId) loopId = window.requestAnimationFrame(loop);
  }

  function apply(r) {
    var run = r.playing && r.visible;
    if (r.generator) {
      if (run) r.generator.start();
      else r.generator.stop();
    }
    if (run) {
      r.figure.classList.add('is-live');
      kick();
    }
  }

  function setPlaying(r, playing) {
    r.playing = playing;
    r.toggle.textContent = playing ? r.labels.pause : r.labels.play;
    apply(r);
  }

  function label(figure, name, fallback) {
    return figure.getAttribute('data-label-' + name) || fallback;
  }

  function controls(figure) {
    var row = figure.querySelector('[data-controls]');
    if (!row) {
      row = document.createElement('div');
      row.className = 'visual-controls';
      figure.appendChild(row);
    }
    row.hidden = false;
    return row;
  }

  function makeToggle(r) {
    var button = document.createElement('button');
    button.type = 'button';
    button.className = 'btn btn-quiet visual-toggle';
    button.addEventListener('click', function () { setPlaying(r, !r.playing); });
    controls(r.figure).insertBefore(button, controls(r.figure).firstChild);
    return button;
  }

  function proxyFor(r) {
    return { update: function (ms) { return r.source.update(ms); } };
  }

  function makeRegion(figure) {
    var palette = colours(figure);
    var r = { figure: figure, source: demo, playing: false, visible: false };
    var waveCanvas = figure.querySelector('canvas[data-role="wave"]');
    var barCanvas = figure.querySelector('canvas[data-role="bars"]');
    if (waveCanvas) r.generator = makeGenerator(waveCanvas, figure, palette);
    if (barCanvas) r.bars = new Bars(barCanvas, parseInt(figure.getAttribute('data-bands'), 10) || 32, palette);
    r.synced = Boolean(r.generator && (barCanvas || figure.getAttribute('data-sync') === 'demo'));
    scale(r);
    r.labels = { pause: label(figure, 'pause', 'Pause animation'), play: label(figure, 'play', 'Play animation') };
    r.toggle = makeToggle(r);
    setupMic(r);
    return r;
  }

  /* ---- Microphone (analyser only) ---- */

  function setupMic(r) {
    var button = r.figure.querySelector('[data-mic]');
    var status = r.figure.querySelector('[data-status]');
    var media = navigator.mediaDevices;
    if (!button || typeof AudioSync !== 'function' || !media || !media.getUserMedia) return;
    button.hidden = false;
    r.mic = { button: button, status: status, on: label(button, 'on', 'Use my microphone'), off: label(button, 'off', 'Stop the microphone') };
    button.textContent = r.mic.on;
    button.addEventListener('click', function () {
      if (r.mic.stream) stopMic(r, button.getAttribute('data-msg-stopped') || '');
      else startMic(r, media);
    });
  }

  function say(r, text) {
    if (r.mic.status) r.mic.status.textContent = text;
  }

  function startMic(r, media) {
    var button = r.mic.button;
    media.getUserMedia({ audio: true }).then(function (stream) {
      var sync = new AudioSync({ fftSize: 2048, smoothingTimeConstant: 0.6 });
      sync.connect(stream);
      if (sync.audioContext.resume) sync.audioContext.resume();
      r.mic.stream = stream;
      r.mic.sync = sync;
      r.source = new MicSignal(sync);
      button.textContent = r.mic.off;
      say(r, button.getAttribute('data-msg-listening') || 'Listening. Nothing is recorded or sent.');
      setPlaying(r, true);
    }).catch(function () {
      say(r, button.getAttribute('data-msg-denied') || 'The microphone is not available, so the demo signal keeps playing.');
    });
  }

  function stopMic(r, message) {
    r.mic.stream.getTracks().forEach(function (track) { track.stop(); });
    r.mic.sync.disconnect();
    r.mic.stream = null;
    r.source = demo;
    r.mic.button.textContent = r.mic.on;
    say(r, message || 'Back to the demo signal.');
  }

  /* ---- Wiring ---- */

  function observe() {
    if (!('IntersectionObserver' in window)) {
      regions.forEach(function (r) { r.visible = true; apply(r); });
      return;
    }
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var r = entry.target.audioRegion;
        r.visible = entry.isIntersecting;
        apply(r);
      });
    }, { rootMargin: '64px' });
    regions.forEach(function (r) {
      r.figure.audioRegion = r;
      seen.observe(r.figure);
    });
  }

  function refit() {
    regions.forEach(function (r) {
      if (r.bars) r.bars.fit();
      scale(r);
    });
  }

  var figures = document.querySelectorAll('figure[data-wave], figure[data-bars], figure[data-analyser]');
  for (var i = 0; i < figures.length; i++) {
    try {
      regions.push(makeRegion(figures[i]));
    } catch (e) {
      /* A canvas the browser cannot draw on keeps its static picture. */
    }
  }
  if (!regions.length) return;
  regions.forEach(function (r) { setPlaying(r, !reduce.matches); });
  observe();
  window.addEventListener('resize', refit);
  reduce.addEventListener('change', function () {
    if (reduce.matches) regions.forEach(function (r) { setPlaying(r, false); });
  });
})();
