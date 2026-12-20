---
name: "Audio"
short_name: "Audio"
title: "Made with Static Site Generator | Audio"
description: "Audio's waveform pages, guides and contact form are built by Static Site Generator and styled with Skeletonic, with every script served locally."
keywords: "static site generator, skeletonic, audio theme, colophon"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "made-with-static-site-generator"
schema: "page"
changefreq: "monthly"
eyebrow: "Colophon"
headline: "How the Audio site is built"
lead: "Markdown pages, the Audio layouts and one Rust generator."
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
lang_code: "EN"
lang_change: "Change language"
label_langs: "Language"
en_current: ' aria-current="true"'
fr_current: ''
---

## Built with SSG

[Static Site Generator](https://static-site-generator.com/) (SSG), an
open-source generator written in Rust, turns this site's Markdown into
static HTML in English and French, with feeds and a sitemap. You can read
its source in [the generator's GitHub repository](https://github.com/sebastienrousseau/static-site-generator).

## Styled with Skeletonic

The bento grid, the documentation pages and the contact form share
[Skeletonic](https://skeletonic.com/), a compact CSS framework, under the
Audio theme's own colours and type.

## Live waves and spectra

The waves on the home page and the signal views guide are drawn by
[Sine Wave Generator](https://github.com/sebastienrousseau/sine-wave-generator), an open-source canvas wave library used under
the MIT licence; its notice ships with the theme. The site serves its own unmodified copy of the
release build, with a subresource integrity hash, so no script comes from
another host. The spectrum is measured in the browser
with a Fourier transform, and the microphone is only used when you press
its button.

## A contact form without server code

The contact page is plain HTML. Its form posts to an endpoint set in
front matter, and the content security policy allows that one origin for
form submissions and no other.

## Gates before publishing

The theme is published only when its pages pass AAA contrast in light and
dark, a link check, a structured data check and a page weight budget.
Find it alongside the others in
[the SSG themes gallery](https://themes.static-site-generator.com/).
