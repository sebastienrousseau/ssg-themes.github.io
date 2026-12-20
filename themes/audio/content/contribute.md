---
name: "Audio"
short_name: "Audio"
title: "Contributing code, docs and translations | Audio"
description: "How to set up Audio with Python, test with your own short clips, add a speech engine and send a focused pull request to the sample project."
keywords: "contribute to audio, python, speech engine"
author: "SSG Theme Suite"
date: "2026-12-08"
news_publication_date: "2026-12-08"
layout: "page"
language: "en-GB"
translation_key: "contribute"
schema: "page"
changefreq: "monthly"
eyebrow: "Contributing"
headline: "Contribute to Audio"
lead: "Code, documentation and translations all go through the same review."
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
## Before your first change

Clone the source, create a virtual environment with Python 3.10 or newer,
install the development requirements and run the tests. Test with short
clips you recorded yourself; never commit someone else's voice.

## Adding an engine

A new [provider](/providers/) keeps audio on the machine until the user
selects it, and reads its key from `.env` and nowhere else.

## Pull requests

Keep each pull request to one purpose, add a test when behaviour changes
and say what changed and why.

## Security problems

Report them in private, as the
[security page](/security/#how-do-i-report-a-vulnerability) explains.
