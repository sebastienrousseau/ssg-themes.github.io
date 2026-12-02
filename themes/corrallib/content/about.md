---
name: "Corral"
short_name: "Corral"
title: "About Corral and its author, Sebastien Rousseau | Corral"
description: "Who builds Corral, why corralctl exists, and the facts about the project: its licence, language, releases and where its source and security policy live."
keywords: "corral author, sebastien rousseau, corralctl project, corralctl licence"
author: "Sebastien Rousseau"
date: "2026-10-25"
news_publication_date: "2026-10-25"
layout: "page"
language: "en-GB"
translation_key: "about"
schema: "page"
changefreq: "monthly"
eyebrow: "About"
headline: "About Corral"
lead: "Corral is an open-source project by Sebastien Rousseau, built to keep a large set of repositories in order on one machine."
---
## Who builds Corral?

[Sebastien Rousseau](https://sebastienrousseau.com/) is a payments leader with
19 years in banking, based in London, who builds open-source software for
ISO 20022 payments, post-quantum cryptography and applied AI for finance.
corralctl is the tool he uses to keep his own workspace of repositories, across
several forges, cloned, current and searchable. He is on
[GitHub](https://github.com/sebastienrousseau) as sebastienrousseau.

## Project facts

| | |
| :--- | :--- |
| **Binary** | `corralctl` |
| **Language** | Go, with no C dependencies |
| **Licence** | GNU General Public License v3.0 |
| **First commit** | March 2026 |
| **Latest release** | [GitHub releases](https://github.com/sebastienrousseau/corralctl/releases/latest) |
| **Source** | [github.com/sebastienrousseau/corralctl](https://github.com/sebastienrousseau/corralctl) |
| **Manual** | [doc.corrallib.com](https://doc.corrallib.com/) |
| **Security policy** | [SECURITY.md](https://github.com/sebastienrousseau/corralctl/security/policy) |
| **Independent checks** | OpenSSF Best Practices passing, Scorecard 8.3 (25 October 2026); see [security](/security/#who-else-has-checked-it) |

The project is pre-1.0 and follows semantic versioning. It treats a change to
what corralctl does to a workspace as breaking even when no flag changes: a
new default layout, a different exit code, or a refusal that becomes
permissive.
