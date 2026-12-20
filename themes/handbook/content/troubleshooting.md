---
title: "Troubleshooting | When a Handbook setup step fails"
description: "What to do when a setup script stops: permissions, a missing package manager, and a shell that does not see new tools."
keywords: "setup guide, troubleshooting, shell scripts, PATH"
date: "2026-12-08"
layout: "page"
changefreq: "yearly"
eyebrow: "Appendix"
headline: "When a setup step fails"
lead: "The three things that most often stop a setup script, and how to get past each of them."
robots: "index, follow"
name: "Handbook"
short_name: "Handbook"
author: "Your Name"
brand_lead: "handbook"
brand_tail: "."
label_home: "handbook home"
logo: ""
logo_type: ""
img_origin: ""
banner: ""
banner_width: ""
banner_height: ""
banner_local: "images/screenshot.png"
banner_alt: "The home page of a single-page setup guide"
org_type: "Person"
org_name: "Your Name"
org_url: "https://example.com/"
copyright_years: "2026"
software_name: "Your Project"
software_description: "Shell scripts that set up a new workstation for software development: a package manager, the tools and apps it installs, and system preferences."
software_language: "Shell"
software_platform: "Unix-like"
software_licence_1: "https://opensource.org/licenses/MIT"
software_licence_2: ""
software_repo: "https://example.com/your-project/"
nav_1_label: "Setup"
nav_1_url: "/#get-started"
nav_2_label: "Packages"
nav_2_url: "/#install-packages"
nav_3_label: "Preferences"
nav_3_url: "/#set-preferences"
nav_4_label: "Source"
nav_4_url: "https://example.com/your-project/"
nav_4_rel: "noopener noreferrer"
foot_1_label: "Sitemap"
foot_1_url: "/sitemap.xml"
foot_2_label: "llms.txt"
foot_2_url: "/llms.txt"
foot_3_label: "Source"
foot_3_url: "https://example.com/your-project/"
foot_3_rel: "noopener noreferrer"
foot_contrib_join: "and the"
foot_contrib_label: "contributors"
foot_contrib_url: "https://example.com/your-project/contributors/"
foot_licence: "Released under the MIT licence."
foot_built: "Built with"
label_skip: "Skip to main content"
label_nav: "Primary"
label_footer_nav: "Site"
label_theme: "Colour mode"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_theme_system: "System"
language: "en-GB"
hreflang: "en"
locale: "en_GB"
schema: "page"
---
<h2 id="permission-denied">Permission denied</h2>

A script that stops with "permission denied" was not marked as
executable. Mark it, then run it again:

```shell
chmod +x ./src/system/setup.sh
```

<h2 id="command-not-found">Command not found</h2>

The package manager is installed but your shell does not know where it
is. Add it to your `PATH` as the [guide](/#3-add-the-package-manager-to-your-path)
shows, then open a new terminal window.

<h2 id="a-package-fails">A package fails to install</h2>

Remove the package from the list in the script, run the script again, and
install that package by hand once the rest is done. Each script carries on
from where it stopped, so nothing is installed twice.
