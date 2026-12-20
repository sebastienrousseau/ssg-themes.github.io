---
name: "Audio"
short_name: "Audio"
title: "Signal views: read a waveform and a spectrum | Audio"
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
brand_name: "Audio"
brand_word: "audio"
app_id: "app"
app_name: "Audio"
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
footer_tagline: "Sample content for the Audio theme."
cta_label: "Install"
cta_path: "getting-started/"
copyright_year: "2026"
copyright_holder: "Example Co"
copyright_url: "https://example.com/"
licence_note: "Sample content under the MIT licence."
wave_scripts: "true"
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

## The waveform view

The waveform view draws the signal over time. A taller wave is a louder
passage, so quiet gaps and sudden peaks stand out before you press play.

<figure class="card-visual" data-wave data-amplitude="0.32" data-layers="1" data-speed="0.004" data-label-pause="Pause animation" data-label-play="Play animation"><div class="lane-stage"><svg class="lane-still" viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="w1" d="M0 60.0 L10 62.1 L20 64.4 L30 66.9 L40 69.4 L50 72.1 L60 74.8 L70 77.5 L80 80.1 L90 82.6 L100 84.9 L110 87.1 L120 89.0 L130 90.6 L140 91.9 L150 92.8 L160 93.3 L170 93.4 L180 93.0 L190 92.3 L200 91.0 L210 89.4 L220 87.3 L230 84.8 L240 82.0 L250 78.9 L260 75.4 L270 71.8 L280 68.0 L290 64.0 L300 60.0 L310 56.0 L320 52.0 L330 48.2 L340 44.6 L350 41.1 L360 38.0 L370 35.2 L380 32.7 L390 30.6 L400 29.0 L410 27.7 L420 27.0 L430 26.6 L440 26.7 L450 27.2 L460 28.1 L470 29.4 L480 31.0 L490 32.9 L500 35.1 L510 37.4 L520 39.9 L530 42.5 L540 45.2 L550 47.9 L560 50.6 L570 53.1 L580 55.6 L590 57.9 L600 60.0"/></svg><canvas data-role="wave"></canvas></div><figcaption class="visual-caption">One wave: level over time.</figcaption></figure>

## Channels, layered

A stereo or multi-track file gets one line per channel on the same time
axis, each in its own colour. Where the lines agree, the channels carry
the same sound.

<figure class="card-visual" data-wave data-amplitude="0.28" data-layers="3" data-speed="0.004" data-label-pause="Pause animation" data-label-play="Play animation"><div class="lane-stage"><svg class="lane-still" viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="w1" d="M0 60.0 L10 61.8 L20 63.9 L30 66.0 L40 68.3 L50 70.6 L60 72.9 L70 75.3 L80 77.6 L90 79.8 L100 81.8 L110 83.7 L120 85.4 L130 86.8 L140 87.9 L150 88.7 L160 89.1 L170 89.2 L180 88.9 L190 88.2 L200 87.1 L210 85.7 L220 83.9 L230 81.7 L240 79.3 L250 76.5 L260 73.5 L270 70.3 L280 67.0 L290 63.5 L300 60.0 L310 56.5 L320 53.0 L330 49.7 L340 46.5 L350 43.5 L360 40.7 L370 38.3 L380 36.1 L390 34.3 L400 32.9 L410 31.8 L420 31.1 L430 30.8 L440 30.9 L450 31.3 L460 32.1 L470 33.2 L480 34.6 L490 36.3 L500 38.2 L510 40.2 L520 42.4 L530 44.7 L540 47.1 L550 49.4 L560 51.7 L570 54.0 L580 56.1 L590 58.2 L600 60.0"/><path class="w2" d="M0 72.1 L10 72.2 L20 72.1 L30 71.8 L40 71.3 L50 70.6 L60 69.6 L70 68.4 L80 67.1 L90 65.5 L100 63.7 L110 61.8 L120 59.7 L130 57.5 L140 55.3 L150 53.0 L160 50.6 L170 48.4 L180 46.1 L190 44.0 L200 42.1 L210 40.3 L220 38.7 L230 37.3 L240 36.2 L250 35.4 L260 34.8 L270 34.6 L280 34.7 L290 35.1 L300 35.8 L310 36.8 L320 38.1 L330 39.7 L340 41.5 L350 43.5 L360 45.7 L370 48.0 L380 50.4 L390 52.9 L400 55.4 L410 57.9 L420 60.3 L430 62.7 L440 65.0 L450 67.0 L460 69.0 L470 70.7 L480 72.2 L490 73.4 L500 74.4 L510 75.2 L520 75.7 L530 75.9 L540 76.0 L550 75.8 L560 75.4 L570 74.8 L580 74.0 L590 73.1 L600 72.1"/><path class="w3" d="M0 54.7 L10 53.6 L20 52.6 L30 51.7 L40 50.7 L50 49.8 L60 49.0 L70 48.3 L80 47.7 L90 47.3 L100 47.0 L110 46.9 L120 46.9 L130 47.2 L140 47.6 L150 48.2 L160 49.0 L170 50.0 L180 51.1 L190 52.4 L200 53.8 L210 55.4 L220 57.0 L230 58.7 L240 60.5 L250 62.3 L260 64.1 L270 65.9 L280 67.6 L290 69.2 L300 70.7 L310 72.1 L320 73.3 L330 74.3 L340 75.2 L350 75.9 L360 76.4 L370 76.6 L380 76.7 L390 76.5 L400 76.2 L410 75.6 L420 74.9 L430 74.0 L440 73.0 L450 71.8 L460 70.5 L470 69.2 L480 67.8 L490 66.4 L500 65.0 L510 63.6 L520 62.2 L530 60.9 L540 59.7 L550 58.5 L560 57.5 L570 56.6 L580 55.8 L590 55.2 L600 54.7"/></svg><canvas data-role="wave"></canvas></div><figcaption class="visual-caption">Three channels drawn on one axis.</figcaption></figure>

## The spectrum view

The spectrum shows how much energy sits at each frequency, from bass on
the left to treble on the right. A kick drum fills the left, a voice sits
in the middle and a hi-hat reaches to the right. This one is measured
with a Fourier transform on every frame the screen draws.

<figure class="card-visual" data-bars data-bands="40" data-label-pause="Pause animation" data-label-play="Play animation"><div class="lane-stage lane-stage--bars"><svg class="lane-still" viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true" focusable="false"><rect x="1.0" y="75.7" width="12.0" height="44.3"/><rect x="16.0" y="62.2" width="12.0" height="57.8"/><rect x="31.0" y="62.2" width="12.0" height="57.8"/><rect x="46.0" y="62.2" width="12.0" height="57.8"/><rect x="61.0" y="73.7" width="12.0" height="46.3"/><rect x="76.0" y="73.7" width="12.0" height="46.3"/><rect x="91.0" y="118.0" width="12.0" height="2.0"/><rect x="106.0" y="118.0" width="12.0" height="2.0"/><rect x="121.0" y="118.0" width="12.0" height="2.0"/><rect x="136.0" y="118.0" width="12.0" height="2.0"/><rect x="151.0" y="118.0" width="12.0" height="2.0"/><rect x="166.0" y="102.2" width="12.0" height="17.8"/><rect x="181.0" y="21.5" width="12.0" height="98.5"/><rect x="196.0" y="21.5" width="12.0" height="98.5"/><rect x="211.0" y="22.2" width="12.0" height="97.8"/><rect x="226.0" y="21.4" width="12.0" height="98.6"/><rect x="241.0" y="21.4" width="12.0" height="98.6"/><rect x="256.0" y="51.5" width="12.0" height="68.5"/><rect x="271.0" y="34.4" width="12.0" height="85.6"/><rect x="286.0" y="36.8" width="12.0" height="83.2"/><rect x="301.0" y="37.3" width="12.0" height="82.7"/><rect x="316.0" y="27.9" width="12.0" height="92.1"/><rect x="331.0" y="42.0" width="12.0" height="78.0"/><rect x="346.0" y="42.0" width="12.0" height="78.0"/><rect x="361.0" y="42.7" width="12.0" height="77.3"/><rect x="376.0" y="118.0" width="12.0" height="2.0"/><rect x="391.0" y="118.0" width="12.0" height="2.0"/><rect x="406.0" y="118.0" width="12.0" height="2.0"/><rect x="421.0" y="111.6" width="12.0" height="8.4"/><rect x="436.0" y="108.1" width="12.0" height="11.9"/><rect x="451.0" y="108.1" width="12.0" height="11.9"/><rect x="466.0" y="101.8" width="12.0" height="18.2"/><rect x="481.0" y="108.5" width="12.0" height="11.5"/><rect x="496.0" y="100.7" width="12.0" height="19.3"/><rect x="511.0" y="98.0" width="12.0" height="22.0"/><rect x="526.0" y="102.9" width="12.0" height="17.1"/><rect x="541.0" y="98.4" width="12.0" height="21.6"/><rect x="556.0" y="102.6" width="12.0" height="17.4"/><rect x="571.0" y="96.8" width="12.0" height="23.2"/><rect x="586.0" y="95.8" width="12.0" height="24.2"/></svg><canvas data-role="bars"></canvas></div><ul class="lane-axis" aria-hidden="true"><li>50 Hz</li><li>200 Hz</li><li>1 kHz</li><li>5 kHz</li></ul><figcaption class="visual-caption">The demo signal as a spectrum, on a log scale from 40 Hz to 8 kHz.</figcaption></figure>

## Follow the beat

In follow mode the waveform swells with the bass and quickens with the
overall energy, so loud passages show from across the room. The wave
library reads the bass and energy of each frame through its
`syncToAudio()` method.

<figure class="card-visual" data-wave data-amplitude="0.14" data-layers="3" data-speed="0.004" data-sync="demo" data-label-pause="Pause animation" data-label-play="Play animation"><div class="lane-stage"><svg class="lane-still" viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="w1" d="M0 60.0 L10 61.5 L20 63.1 L30 64.8 L40 66.6 L50 68.5 L60 70.3 L70 72.2 L80 74.1 L90 75.8 L100 77.5 L110 79.0 L120 80.3 L130 81.4 L140 82.3 L150 82.9 L160 83.3 L170 83.4 L180 83.1 L190 82.6 L200 81.7 L210 80.6 L220 79.1 L230 77.4 L240 75.4 L250 73.2 L260 70.8 L270 68.3 L280 65.6 L290 62.8 L300 60.0 L310 57.2 L320 54.4 L330 51.7 L340 49.2 L350 46.8 L360 44.6 L370 42.6 L380 40.9 L390 39.4 L400 38.3 L410 37.4 L420 36.9 L430 36.6 L440 36.7 L450 37.1 L460 37.7 L470 38.6 L480 39.7 L490 41.0 L500 42.5 L510 44.2 L520 45.9 L530 47.8 L540 49.7 L550 51.5 L560 53.4 L570 55.2 L580 56.9 L590 58.5 L600 60.0"/><path class="w2" d="M0 69.7 L10 69.8 L20 69.7 L30 69.5 L40 69.0 L50 68.5 L60 67.7 L70 66.8 L80 65.6 L90 64.4 L100 63.0 L110 61.4 L120 59.8 L130 58.0 L140 56.2 L150 54.4 L160 52.5 L170 50.7 L180 48.9 L190 47.2 L200 45.6 L210 44.2 L220 42.9 L230 41.8 L240 41.0 L250 40.3 L260 39.9 L270 39.7 L280 39.8 L290 40.1 L300 40.7 L310 41.5 L320 42.5 L330 43.8 L340 45.2 L350 46.8 L360 48.5 L370 50.4 L380 52.3 L390 54.3 L400 56.3 L410 58.3 L420 60.3 L430 62.2 L440 64.0 L450 65.6 L460 67.2 L470 68.5 L480 69.7 L490 70.7 L500 71.5 L510 72.1 L520 72.6 L530 72.8 L540 72.8 L550 72.6 L560 72.3 L570 71.8 L580 71.2 L590 70.5 L600 69.7"/><path class="w3" d="M0 55.7 L10 54.9 L20 54.1 L30 53.3 L40 52.6 L50 51.9 L60 51.2 L70 50.7 L80 50.2 L90 49.8 L100 49.6 L110 49.5 L120 49.6 L130 49.7 L140 50.1 L150 50.6 L160 51.2 L170 52.0 L180 52.9 L190 53.9 L200 55.1 L210 56.3 L220 57.6 L230 59.0 L240 60.4 L250 61.8 L260 63.3 L270 64.7 L280 66.1 L290 67.3 L300 68.6 L310 69.7 L320 70.6 L330 71.5 L340 72.2 L350 72.7 L360 73.1 L370 73.3 L380 73.3 L390 73.2 L400 72.9 L410 72.5 L420 71.9 L430 71.2 L440 70.4 L450 69.4 L460 68.4 L470 67.4 L480 66.2 L490 65.1 L500 64.0 L510 62.8 L520 61.8 L530 60.7 L540 59.7 L550 58.8 L560 58.0 L570 57.3 L580 56.6 L590 56.1 L600 55.7"/></svg><canvas data-role="wave"></canvas></div><figcaption class="visual-caption">Three waves following the bass and energy of the demo signal.</figcaption></figure>

## Motion stays in your hands

Every view has its own Pause button. If your system asks for reduced
motion, the views show a still picture until you press Play, and a view
scrolled out of sight stops drawing. Without JavaScript you see the same
still pictures.
