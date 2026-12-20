---
name: "Scaffold"
short_name: "Framework"
author: "Your Name"
theme_color: "#0050a8"
img_origin: ""
form_origin: "https://example.com"
org_type: "Organization"
org_name: "Your Organisation"
org_url: "https://example.com/"
copyright_year: "2026"
software_name: "your-framework"
software_language: "CSS"
software_runtime: "Any modern browser"
software_repo: "https://example.com/your-framework"
software_version: "1.0.0"
software_licence: "https://opensource.org/licenses/MIT"
date: "2026-12-08"
news_publication_date: "2026-12-08"
schema: "page"
changefreq: "monthly"
language: "en-GB"
locale: "en_GB"
licence_note: "Released under the MIT licence."
tagline: "A small, accessible CSS framework: one stylesheet, cascade layers, light and dark tokens, and no JavaScript."
home_url: "/"
nav_1_label: "Get started"
nav_1_url: "/getting-started/"
nav_2_label: "Components"
nav_2_url: "/components/"
nav_3_label: "Contact"
nav_3_url: "/contact/"
nav_cta_label: "Download"
nav_cta_url: "/getting-started/"
foot_a_title: "Guides"
foot_a_1_label: "Get started"
foot_a_1_url: "/getting-started/"
foot_a_2_label: "Components"
foot_a_2_url: "/components/"
foot_b_title: "Project"
foot_b_1_label: "Contact"
foot_b_1_url: "/contact/"
foot_b_2_label: "RSS feed"
foot_b_2_url: "/rss.xml"
foot_b_3_label: "Sitemap"
foot_b_3_url: "/sitemap.xml"
foot_c_title: "Languages"
foot_c_1_label: "English"
foot_c_1_url: "/"
foot_c_2_label: "Français"
foot_c_2_url: "/fr/"
title: "Get started | Scaffold CSS framework"
description: "Install Scaffold from a package manager or as a single file, link the stylesheet before your own, and override its tokens in your own cascade layer."
keywords: "install css framework, getting started, cascade layers, design tokens"
layout: "page"
translation_key: "getting-started"
slug: "getting-started"
eyebrow: "Guide"
headline: "Install, link and theme Scaffold"
lead: "Three steps: install, link, and make it yours."
---

## 1. Install

Add the package with your package manager, or download the single
stylesheet and serve it from your own site.

```
npm install your-framework
```

## 2. Link the stylesheet

Load it before your own styles, so your rules come later in the cascade.

```
<link rel="stylesheet" href="/css/your-framework.min.css">
<link rel="stylesheet" href="/css/site.css">
```

## 3. Make it yours

Override a token in your own layer. Nothing else needs to change.

```
@layer site {
  :root { --accent: #0050a8; }
}
```

Next, browse the [components](/components/).
