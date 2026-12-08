---
title: "Prepare the Machine | Your Guide"
description: "Write the installer to a USB drive, check its checksum and set the firmware options the installer needs on this hardware."
keywords: "prepare, usb installer, checksum, firmware"
layout: "doc"
schema_type: "TechArticle"
headline: "Prepare the Machine"
eyebrow: "Installation"
section: "Guide"
section_href: "/guide/introduction/"
prev_href: "/guide/requirements/"
prev_label: "Requirements"
next_href: "/guide/install/"
next_label: "Run the Installer"
date: "2026-12-08"
language: "en-GB"
locale: "en_GB"
schema: "page"
changefreq: "monthly"
item_pub_date: "Tue, 08 Dec 2026 08:00:00 +0000"
last_build_date: "Tue, 08 Dec 2026 08:00:00 +0000"
robots: "index, follow"
name: "Your Guide"
short_name: "Your Guide"
author: "Your Team"
hreflang: "en"
brand_label: "Your Guide"
site_description: "A field-tested, step-by-step guide to installing and tuning a Linux workstation on a laptop, with the scripts that automate each step."
logo: ""
favicon: ""
icon_apple: ""
img_origin: ""
og_image: ""
og_image_width: ""
og_image_height: ""
og_image_local: "images/screenshot.png"
og_image_alt: "The home page of a step-by-step installation guide"
org_type: "Organization"
org_name: "Your Team"
org_url: "https://example.com/"
copyright_year: "2026"
licence_note: "Published under the MIT licence."
footer_note: "A field-tested guide and scripts for installing and tuning a Linux workstation on a laptop."
nav_1_label: "Guide"
nav_1_url: "/guide/introduction/"
nav_1_section: "/guide/"
nav_2_label: "Scripts"
nav_2_url: "/scripts/overview/"
nav_2_section: "/scripts/"
nav_3_label: "Changelog"
nav_3_url: "/changelog/"
nav_3_section: "/changelog/"
foot_a_title: "Documentation"
foot_a_1_label: "Guide"
foot_a_1_url: "/guide/introduction/"
foot_a_2_label: "Scripts"
foot_a_2_url: "/scripts/overview/"
foot_a_3_label: "Changelog"
foot_a_3_url: "/changelog/"
foot_b_title: "Resources"
foot_b_1_label: "Source code"
foot_b_1_url: "https://example.com/source/"
foot_b_2_label: "Issue tracker"
foot_b_2_url: "https://example.com/issues/"
foot_c_title: "Site"
foot_c_1_label: "Privacy"
foot_c_1_url: "/privacy/"
foot_c_2_label: "RSS"
foot_c_2_url: "/rss.xml"
foot_c_3_label: "Sitemap"
foot_c_3_url: "/sitemap.xml"
side_label: "Guide pages"
side_1_h: "Getting Started"
side_1_1_label: "Introduction"
side_1_1_url: "/guide/introduction/"
side_1_2_label: "Requirements"
side_1_2_url: "/guide/requirements/"
side_2_h: "Installation"
side_2_1_label: "Prepare the Machine"
side_2_1_url: "/guide/prepare/"
side_2_2_label: "Run the Installer"
side_2_2_url: "/guide/install/"
side_3_h: "After Installing"
side_3_1_label: "Configure the System"
side_3_1_url: "/guide/configure/"
side_4_h: "Reference"
side_4_1_label: "Troubleshooting"
side_4_1_url: "/guide/troubleshooting/"
nav_1_cur: " aria-current=\"true\""
nav_2_cur: ""
nav_3_cur: ""
side_1_1_cur: ""
side_1_2_cur: ""
side_2_1_cur: " aria-current=\"page\""
side_2_2_cur: ""
side_3_1_cur: ""
side_4_1_cur: ""
---
## Check the download

Compare the checksum of the installer image with the one published beside it:

```bash
sha256sum installer.iso
# Compare the output with the published SHA256SUMS file
grep installer.iso SHA256SUMS
```

## Write the USB drive

Replace `/dev/sdX` with your USB drive. Writing to the wrong device erases it.

```bash
sudo dd if=installer.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

<div class="callout callout-danger" role="note">

**Danger**

Run `lsblk` first and make sure `/dev/sdX` is the USB drive, not the laptop's own disk.

</div>
