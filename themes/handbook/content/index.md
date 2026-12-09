---
title: "Workstation Setup Guide | Your Project"
description: "Set up a new workstation for software development in one page: the command-line tools, a package manager, the apps and fonts it installs, and system preferences."
keywords: "setup guide, workstation, developer setup, shell scripts, package manager, dotfiles"
date: "2026-12-08"
layout: "index"
changefreq: "monthly"
eyebrow: "Setup guide"
headline: "Workstation Setup Guide"
headline_id: "workstation-setup-guide"
lead: "Shell scripts and steps that get a new machine ready for software development: a package manager, the tools and apps it installs, and system preferences."
cta_1_label: "Download the scripts"
cta_1_url: "https://example.com/your-project/releases/"
cta_1_rel: "noopener noreferrer"
cta_2_label: "Read the source"
cta_2_url: "https://example.com/your-project/"
cta_2_rel: "noopener noreferrer"
hero_img: "images/hero.svg"
hero_srcset: ""
hero_img_width: "840"
hero_img_height: "420"
hero_img_alt: "A terminal window running the setup script, with a list of finished steps"
robots: "index, follow"
name: "Your Project"
short_name: "Your Project"
author: "Your Name"
brand_lead: "yourproject"
brand_tail: "."
label_home: "yourproject home"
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
<h2 id="contents">Contents</h2>

<nav class="toc" aria-labelledby="contents">

- [What the scripts do](#what-the-scripts-do)
- [What is in the repository](#what-is-in-the-repository)
- [Get started](#get-started)
  - [1. Open a terminal](#1-open-a-terminal)
  - [2. Run the setup script](#2-run-the-setup-script)
  - [3. Add the package manager to your PATH](#3-add-the-package-manager-to-your-path)
- [Install packages](#install-packages)
  - [1. Desktop apps](#1-desktop-apps)
  - [2. Fonts](#2-fonts)
  - [3. Command-line tools](#3-command-line-tools)
- [Set preferences](#set-preferences)
- [Updates](#updates)
- [Contributing](#contributing)
- [Licence](#licence)

</nav>

<h2 id="what-the-scripts-do">What the scripts do</h2>

- Install the essential tools: a compiler toolchain, Git and a package
  manager.
- Configure the terminal and the shell.
- Install the desktop apps, fonts and command-line tools on your list.
- Apply system preferences that suit development work.

Each script is short and readable. Run them in order the first time, then
again whenever you want to bring a machine up to date.

<h2 id="what-is-in-the-repository">What is in the repository</h2>

Download a [release](https://example.com/your-project/releases/) or clone
the repository, then run the commands below from its top-level folder.

```shell
git clone https://example.com/your-project.git
cd your-project
```

```text
src
├── packages
│   ├── apps.sh
│   ├── fonts.sh
│   └── tools.sh
└── system
    ├── preferences.sh
    └── setup.sh
```

<h2 id="get-started">Get started</h2>

Start from a freshly installed machine with your user account set up and
the latest system updates applied.

<h3 id="1-open-a-terminal">1. Open a terminal</h3>

- **Open a terminal** from your applications menu.
- **Install the compiler toolchain** that your system offers, if it is
  not there yet.

<h3 id="2-run-the-setup-script">2. Run the setup script</h3>

In the terminal, run:

```shell
chmod +x ./src/system/setup.sh && sh ./src/system/setup.sh
```

The script installs or updates:

- the **package manager**; when it is already there, it updates its
  package lists and upgrades what it has installed;
- **Git**, if it is missing;
- the **`locate` command**, to find files by name.

<h3 id="3-add-the-package-manager-to-your-path">3. Add the package manager to your PATH</h3>

Add the package manager to your `PATH` environment variable, so new shells
find the tools it installs:

```shell
echo 'export PATH="/opt/packages/bin:$PATH"' >> ~/.profile
. ~/.profile
```

Then open a new terminal window.

<h2 id="install-packages">Install packages</h2>

Each script below installs a list you can edit before you run it.

<h3 id="1-desktop-apps">1. Desktop apps</h3>

Installs the desktop apps on your list, such as an editor and a browser:

```shell
chmod +x ./src/packages/apps.sh && sh ./src/packages/apps.sh
```

<h3 id="2-fonts">2. Fonts</h3>

Installs a selection of fonts for code and for reading, so you can search
for, install and remove them like any other package:

```shell
chmod +x ./src/packages/fonts.sh && sh ./src/packages/fonts.sh
```

<h3 id="3-command-line-tools">3. Command-line tools</h3>

Installs the command-line tools on your list:

```shell
chmod +x ./src/packages/tools.sh && sh ./src/packages/tools.sh
```

<h2 id="set-preferences">Set preferences</h2>

The preferences script writes the settings that the system and many apps
read, such as key repeat, file-manager views and screenshot locations:

```shell
chmod +x ./src/system/preferences.sh && sh ./src/system/preferences.sh
```

Read the script before you run it: every setting has a comment saying what
it changes.

<h2 id="updates">Updates</h2>

Each release and its changes are listed on the
[releases page](https://example.com/your-project/releases/). See also the
[troubleshooting notes](/troubleshooting/).

<h2 id="contributing">Contributing</h2>

Contributions are welcome: start with the
[contributing guidelines](https://example.com/your-project/contributing/).

<h2 id="licence">Licence</h2>

Your Project is released under the
[MIT licence](https://opensource.org/licenses/MIT).
