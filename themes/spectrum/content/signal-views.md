---
name: "Spectrum"
short_name: "Spectrum"
title: "Signal views: read a waveform and a spectrum | Spectrum"
description: "How the sample dashboard draws audio: a waveform, layered channels, a frequency spectrum and beat follow, each running live and pausable."
keywords: "waveform, spectrum analyser, audio visualisation, frequency spectrum"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "signal-views"
schema: "page"
changefreq: "monthly"
eyebrow: "Signal views"
headline: "Read your audio at a glance"
lead: "The sample dashboard draws a recording four ways. Each view below runs live on a demo signal synthesised in your browser."
brand_name: "Spectrum"
brand_word: "spectrum"
app_id: "app"
app_name: "Spectrum"
app_os: "macOS, Linux, Windows"
app_language: "Python"
app_license_url: "https://opensource.org/licenses/MIT"
app_license_url_alt: "https://www.apache.org/licenses/LICENSE-2.0"
repo_url: "https://example.com/source/"
download_url: "https://example.com/download/"
author_type: "Organization"
author_name: "Example Co"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
form_origin: "https://example.com"
nav_feature_1_path: "features/#capture"
nav_feature_2_path: "features/#transcription"
nav_feature_3_path: "features/#signal-analysis"
nav_feature_4_path: "features/#dashboard"
nav_doc_1_path: "getting-started/"
nav_doc_2_path: "documentation/"
nav_doc_3_path: "providers/"
nav_doc_4_path: "changelog/"
footer_feature_1_path: "features/#capture"
footer_feature_2_path: "features/#transcription"
footer_feature_3_path: "features/#signal-analysis"
footer_feature_4_path: "features/#reports"
footer_feature_5_path: "features/#export"
footer_feature_6_path: "features/#dashboard"
footer_doc_1_path: "documentation/"
footer_doc_2_path: "signal-views/"
app_description: "A command-line tool and local dashboard that records audio, turns speech into text and measures the signal."
repo_label: "Source code"
nav_feature_1_title: "Capture"
nav_feature_1_desc: "Record from any input device."
nav_feature_2_title: "Speech to text"
nav_feature_2_desc: "Transcripts with timestamps."
nav_feature_3_title: "Signal analysis"
nav_feature_3_desc: "Levels, loudness and spectrum."
nav_feature_4_title: "Dashboard"
nav_feature_4_desc: "A local web UI and REST API."
nav_doc_1_title: "Getting started"
nav_doc_1_desc: "Install and analyse a first file."
nav_doc_2_title: "Reference"
nav_doc_2_desc: "Commands and configuration."
nav_doc_3_title: "Providers"
nav_doc_3_desc: "Local and remote processing engines."
nav_doc_4_title: "Changelog"
nav_doc_4_desc: "What changed recently."
footer_feature_1_label: "Capture"
footer_feature_2_label: "Speech to text"
footer_feature_3_label: "Signal analysis"
footer_feature_4_label: "Reports"
footer_feature_5_label: "Export"
footer_feature_6_label: "Dashboard"
footer_doc_1_label: "Reference"
footer_doc_2_label: "Signal views"
footer_tagline: "Sample content for the Spectrum theme."
cta_label: "Install"
cta_path: "getting-started/"
copyright_year: "2026"
copyright_holder: "Example Co"
copyright_url: "https://example.com/"
licence_note: "Sample content under the MIT licence."
wave_scripts: "true"
---

## The waveform view

The waveform view draws the signal over time. A taller wave is a louder
passage, so quiet gaps and sudden peaks stand out before you press play.

<figure class="card-visual" data-wave data-amplitude="34" data-layers="1" data-speed="0.004" data-label-pause="Pause animation" data-label-play="Play animation"><div class="lane-stage"><svg class="lane-still" viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="w1" d="M0 60.0 L10 61.9 L20 63.9 L30 66.1 L40 68.4 L50 70.7 L60 73.1 L70 75.5 L80 77.8 L90 80.0 L100 82.1 L110 84.0 L120 85.7 L130 87.1 L140 88.2 L150 89.0 L160 89.5 L170 89.6 L180 89.2 L190 88.6 L200 87.5 L210 86.0 L220 84.2 L230 82.0 L240 79.5 L250 76.7 L260 73.7 L270 70.4 L280 67.0 L290 63.6 L300 60.0 L310 56.4 L320 53.0 L330 49.6 L340 46.3 L350 43.3 L360 40.5 L370 38.0 L380 35.8 L390 34.0 L400 32.5 L410 31.4 L420 30.8 L430 30.4 L440 30.5 L450 31.0 L460 31.8 L470 32.9 L480 34.3 L490 36.0 L500 37.9 L510 40.0 L520 42.2 L530 44.5 L540 46.9 L550 49.3 L560 51.6 L570 53.9 L580 56.1 L590 58.1 L600 60.0"/></svg><canvas data-role="wave"></canvas></div><figcaption class="visual-caption">One wave: level over time.</figcaption></figure>

## Channels, layered

A stereo or multi-track file gets one line per channel on the same time
axis, each in its own colour. Where the lines agree, the channels carry
the same sound.

<figure class="card-visual" data-wave data-amplitude="30" data-layers="3" data-speed="0.004" data-label-pause="Pause animation" data-label-play="Play animation"><div class="lane-stage"><svg class="lane-still" viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="w1" d="M0 60.0 L10 61.6 L20 63.4 L30 65.4 L40 67.4 L50 69.4 L60 71.5 L70 73.6 L80 75.7 L90 77.6 L100 79.5 L110 81.2 L120 82.7 L130 83.9 L140 84.9 L150 85.6 L160 86.0 L170 86.1 L180 85.8 L190 85.2 L200 84.2 L210 82.9 L220 81.3 L230 79.4 L240 77.2 L250 74.7 L260 72.1 L270 69.2 L280 66.2 L290 63.1 L300 60.0 L310 56.9 L320 53.8 L330 50.8 L340 47.9 L350 45.3 L360 42.8 L370 40.6 L380 38.7 L390 37.1 L400 35.8 L410 34.8 L420 34.2 L430 33.9 L440 34.0 L450 34.4 L460 35.1 L470 36.1 L480 37.3 L490 38.8 L500 40.5 L510 42.4 L520 44.3 L530 46.4 L540 48.5 L550 50.6 L560 52.6 L570 54.6 L580 56.6 L590 58.4 L600 60.0"/><path class="w2" d="M0 70.8 L10 70.9 L20 70.8 L30 70.5 L40 70.1 L50 69.4 L60 68.6 L70 67.5 L80 66.3 L90 64.9 L100 63.3 L110 61.6 L120 59.7 L130 57.8 L140 55.8 L150 53.7 L160 51.6 L170 49.6 L180 47.6 L190 45.7 L200 44.0 L210 42.4 L220 40.9 L230 39.7 L240 38.7 L250 38.0 L260 37.5 L270 37.3 L280 37.4 L290 37.8 L300 38.4 L310 39.3 L320 40.5 L330 41.9 L340 43.5 L350 45.3 L360 47.2 L370 49.3 L380 51.4 L390 53.6 L400 55.9 L410 58.1 L420 60.3 L430 62.4 L440 64.4 L450 66.3 L460 68.0 L470 69.5 L480 70.9 L490 72.0 L500 72.9 L510 73.6 L520 74.0 L530 74.2 L540 74.3 L550 74.1 L560 73.7 L570 73.2 L580 72.5 L590 71.7 L600 70.8"/><path class="w3" d="M0 55.2 L10 54.3 L20 53.4 L30 52.5 L40 51.7 L50 50.9 L60 50.2 L70 49.6 L80 49.1 L90 48.7 L100 48.4 L110 48.3 L120 48.3 L130 48.6 L140 48.9 L150 49.5 L160 50.2 L170 51.0 L180 52.1 L190 53.2 L200 54.5 L210 55.9 L220 57.3 L230 58.9 L240 60.5 L250 62.1 L260 63.7 L270 65.2 L280 66.8 L290 68.2 L300 69.5 L310 70.8 L320 71.9 L330 72.8 L340 73.6 L350 74.2 L360 74.6 L370 74.8 L380 74.9 L390 74.7 L400 74.4 L410 73.9 L420 73.3 L430 72.5 L440 71.6 L450 70.5 L460 69.4 L470 68.2 L480 67.0 L490 65.7 L500 64.4 L510 63.2 L520 62.0 L530 60.8 L540 59.7 L550 58.7 L560 57.8 L570 57.0 L580 56.3 L590 55.7 L600 55.2"/></svg><canvas data-role="wave"></canvas></div><figcaption class="visual-caption">Three channels drawn on one axis.</figcaption></figure>

## The spectrum view

The spectrum shows how much energy sits at each frequency, from bass on
the left to treble on the right. A kick drum fills the left, a voice sits
in the middle and a hi-hat reaches to the right. This one is measured
with a Fourier transform on every frame the screen draws.

<figure class="card-visual" data-bars data-bands="40" data-label-pause="Pause animation" data-label-play="Play animation"><div class="lane-stage lane-stage--bars"><svg class="lane-still" viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true" focusable="false"><rect x="1.0" y="59.1" width="12.0" height="60.9"/><rect x="16.0" y="48.4" width="12.0" height="71.6"/><rect x="31.0" y="48.4" width="12.0" height="71.6"/><rect x="46.0" y="48.4" width="12.0" height="71.6"/><rect x="61.0" y="57.5" width="12.0" height="62.5"/><rect x="76.0" y="57.5" width="12.0" height="62.5"/><rect x="91.0" y="99.4" width="12.0" height="20.6"/><rect x="106.0" y="117.7" width="12.0" height="2.3"/><rect x="121.0" y="118.0" width="12.0" height="2.0"/><rect x="136.0" y="118.0" width="12.0" height="2.0"/><rect x="151.0" y="118.0" width="12.0" height="2.0"/><rect x="166.0" y="85.3" width="12.0" height="34.7"/><rect x="181.0" y="22.0" width="12.0" height="98.0"/><rect x="196.0" y="22.0" width="12.0" height="98.0"/><rect x="211.0" y="22.6" width="12.0" height="97.4"/><rect x="226.0" y="22.0" width="12.0" height="98.0"/><rect x="241.0" y="22.0" width="12.0" height="98.0"/><rect x="256.0" y="45.7" width="12.0" height="74.3"/><rect x="271.0" y="32.2" width="12.0" height="87.8"/><rect x="286.0" y="34.1" width="12.0" height="85.9"/><rect x="301.0" y="34.5" width="12.0" height="85.5"/><rect x="316.0" y="27.1" width="12.0" height="92.9"/><rect x="331.0" y="38.2" width="12.0" height="81.8"/><rect x="346.0" y="38.2" width="12.0" height="81.8"/><rect x="361.0" y="38.8" width="12.0" height="81.2"/><rect x="376.0" y="102.9" width="12.0" height="17.1"/><rect x="391.0" y="102.6" width="12.0" height="17.4"/><rect x="406.0" y="102.9" width="12.0" height="17.1"/><rect x="421.0" y="91.5" width="12.0" height="28.5"/><rect x="436.0" y="89.7" width="12.0" height="30.3"/><rect x="451.0" y="87.7" width="12.0" height="32.3"/><rect x="466.0" y="86.7" width="12.0" height="33.3"/><rect x="481.0" y="86.4" width="12.0" height="33.6"/><rect x="496.0" y="83.1" width="12.0" height="36.9"/><rect x="511.0" y="82.3" width="12.0" height="37.7"/><rect x="526.0" y="85.2" width="12.0" height="34.8"/><rect x="541.0" y="82.1" width="12.0" height="37.9"/><rect x="556.0" y="86.3" width="12.0" height="33.7"/><rect x="571.0" y="77.4" width="12.0" height="42.6"/><rect x="586.0" y="78.7" width="12.0" height="41.3"/></svg><canvas data-role="bars"></canvas></div><ul class="lane-axis" aria-hidden="true"><li>50 Hz</li><li>200 Hz</li><li>1 kHz</li><li>5 kHz</li></ul><figcaption class="visual-caption">The demo signal as a spectrum, on a log scale from 40 Hz to 8 kHz.</figcaption></figure>

## Follow the beat

In follow mode the waveform swells with the bass and quickens with the
overall energy, so loud passages show from across the room. The
[Sine Wave Generator](https://github.com/sebastienrousseau/sine-wave-generator)
library drives it through its `syncToAudio()` method.

<figure class="card-visual" data-wave data-amplitude="16" data-layers="3" data-speed="0.004" data-sync="demo" data-label-pause="Pause animation" data-label-play="Play animation"><div class="lane-stage"><svg class="lane-still" viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="w1" d="M0 60.0 L10 61.4 L20 62.9 L30 64.6 L40 66.3 L50 68.1 L60 69.8 L70 71.6 L80 73.4 L90 75.1 L100 76.6 L110 78.1 L120 79.3 L130 80.4 L140 81.2 L150 81.9 L160 82.2 L170 82.3 L180 82.0 L190 81.5 L200 80.7 L210 79.6 L220 78.2 L230 76.6 L240 74.7 L250 72.6 L260 70.3 L270 67.9 L280 65.3 L290 62.7 L300 60.0 L310 57.3 L320 54.7 L330 52.1 L340 49.7 L350 47.4 L360 45.3 L370 43.4 L380 41.8 L390 40.4 L400 39.3 L410 38.5 L420 38.0 L430 37.7 L440 37.8 L450 38.1 L460 38.8 L470 39.6 L480 40.7 L490 41.9 L500 43.4 L510 44.9 L520 46.6 L530 48.4 L540 50.2 L550 51.9 L560 53.7 L570 55.4 L580 57.1 L590 58.6 L600 60.0"/><path class="w2" d="M0 69.2 L10 69.3 L20 69.2 L30 69.0 L40 68.6 L50 68.1 L60 67.3 L70 66.4 L80 65.4 L90 64.2 L100 62.8 L110 61.3 L120 59.8 L130 58.1 L140 56.4 L150 54.6 L160 52.9 L170 51.1 L180 49.4 L190 47.8 L200 46.3 L210 45.0 L220 43.7 L230 42.7 L240 41.9 L250 41.2 L260 40.8 L270 40.7 L280 40.7 L290 41.0 L300 41.6 L310 42.4 L320 43.3 L330 44.5 L340 45.9 L350 47.4 L360 49.1 L370 50.8 L380 52.7 L390 54.6 L400 56.5 L410 58.4 L420 60.3 L430 62.1 L440 63.8 L450 65.4 L460 66.8 L470 68.1 L480 69.3 L490 70.2 L500 71.0 L510 71.6 L520 72.0 L530 72.2 L540 72.2 L550 72.0 L560 71.7 L570 71.2 L580 70.7 L590 70.0 L600 69.2"/><path class="w3" d="M0 55.9 L10 55.2 L20 54.4 L30 53.6 L40 52.9 L50 52.2 L60 51.6 L70 51.1 L80 50.7 L90 50.3 L100 50.1 L110 50.0 L120 50.1 L130 50.2 L140 50.6 L150 51.0 L160 51.6 L170 52.4 L180 53.2 L190 54.2 L200 55.3 L210 56.5 L220 57.7 L230 59.0 L240 60.4 L250 61.8 L260 63.1 L270 64.5 L280 65.8 L290 67.0 L300 68.1 L310 69.2 L320 70.1 L330 70.9 L340 71.6 L350 72.1 L360 72.5 L370 72.7 L380 72.7 L390 72.6 L400 72.3 L410 71.9 L420 71.3 L430 70.7 L440 69.9 L450 69.0 L460 68.0 L470 67.0 L480 66.0 L490 64.9 L500 63.8 L510 62.7 L520 61.7 L530 60.7 L540 59.7 L550 58.9 L560 58.1 L570 57.4 L580 56.8 L590 56.3 L600 55.9"/></svg><canvas data-role="wave"></canvas></div><figcaption class="visual-caption">Three waves following the bass and energy of the demo signal.</figcaption></figure>

## Motion stays in your hands

Every view has its own Pause button. If your system asks for reduced
motion, the views show a still picture until you press Play, and a view
scrolled out of sight stops drawing. Without JavaScript you see the same
still pictures.
