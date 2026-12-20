---
name: "Tamberly"
short_name: "Tamberly"
title: "Colophon: how the Tamberly site is built | Tamberly"
description: "How the Tamberly site is built and published: Markdown pages, an open-source project theme for SSG, and the checks CI runs before each deploy."
keywords: "colophon, static site, SSG"
author: "SSG Theme Suite"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "yearly"
eyebrow: "Colophon"
headline: "How the Tamberly site is built"
lead: "Plain Markdown in, a checked static site out."
crumb_label: "Colophon"
brand_mark: "T"
brand_name: "Tamberly"
nav_extra_label: "Changelog"
nav_extra_url: "/changelog/"
nav_install_label: "Install v2.1.0"
nav_install_href: "getting-started/#install-tamberly"
nav_repo_label: "Tamberly on GitHub"
og_image: "https://cloudcdn.pro/stocks/images/digital-nodes-1200.webp"
og_image_width: "1200"
og_image_height: "672"
form_origin: "https://example.com"
app_id: "app"
app_name: "Tamberly"
app_description: "A free, open-source command-line tool that builds a project, checks the result and signs every release."
app_os: "Linux, macOS, Windows"
app_language: "Rust"
app_price_currency: "GBP"
repo_url: "https://example.com/opensource/source/"
repo_label: "Source code"
package_url: "https://example.com/opensource/download/"
package_label: "Downloads"
api_url: "https://example.com/opensource/api/"
author_name: "The Tamberly maintainers"
author_url: "https://example.com/"
author_same_as: "https://example.com/about/"
migration_label: "Migration guide"
licence_href: "terms/#the-mit-licence"
copyright_year: "2026"
copyright_url: "https://example.com/"
copyright_holder: "The Tamberly maintainers"
licence_note: "Tamberly is a fictional sample project, free and open source under the MIT licence."
app_license: '"https://opensource.org/licenses/MIT"'
---
## What is it made from?

Each page is a Markdown file with front matter, built by
[SSG](https://static-site-generator.com/) with an open-source project
theme. The social card image comes from cloudcdn.pro; everything else is
served from the site's own origin.

## What runs before a deploy?

CI builds every change, checks the theme's colour contrast, then runs the
generator's quality gate and audit: structured data, links, metadata,
accessibility, the content security policy and Subresource Integrity
hashes. A failure stops the deployment, the same way `tamberly check` stops
a release.
