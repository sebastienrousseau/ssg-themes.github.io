# Manual

A theme for software manuals: the documentation of a command-line tool, a library or an app, split into the four kinds of page readers come for. Tutorials, how-to guides, concepts and reference share one grouped sidebar; every guide page carries breadcrumbs, an abstract, a version badge, an "On this page" list, copyable code, See also links, a pager and a footer with the last-updated date, an edit link and a report link. The site offers search, a version menu, a Markdown copy of each page and an `llms.txt` index for language models. Green light and dark tokens are gated at WCAG AAA, with a Display P3 accent.

- **Demo:** <https://themes.static-site-generator.com/manual/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.50+ (built and gated with 0.0.77)
- **Category:** Documentation

The layouts are anonymous: they print no site, product or person. Every brand string comes from front matter, so a site keeps its name, logo, links and copyright holder in its own content and its `_layouts/` stay byte-identical to this theme's.

## How the manual is organised

The sample follows [Diátaxis](https://diataxis.fr/): each part answers one kind of need, and the top bar, the sidebar groups and the four tiles on the home page all use the same split.

| Part | Diátaxis kind | Reader is | Sample pages |
| --- | --- | --- | --- |
| Get started | Tutorial | learning by doing | Install, Your first snapshot |
| Guides | How-to guide | doing one job | Exclude files, Restore, Schedule, Fix errors |
| Concepts | Explanation | understanding | How snapshots work, How retention works |
| Reference | Reference | looking something up | Commands, Configuration file |

The home page follows the same order a newcomer needs: what the manual covers with the current version, supported systems and update date; the install one-liner with a copy button; a real terminal session, as text; the four parts as a bento grid; popular tasks; areas of the product; and where to get help.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, Open Graph, icons, feeds, the optional Markdown alternate and `llms.txt` links, JSON-LD (`WebSite`, author, a page node typed by `schema_type` with an optional `dateModified`, and an optional `BreadcrumbList`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html` | Top bar: brand, menu toggle, up to six section links and an optional primary action, an optional version menu, the search slot, an optional source-code link and the System / Light / Dark mode control |
| `_layouts/footer.html` | Site name and note, up to three link columns of six links, the copyright line and the "Made with Static Site Generator" link |
| `_layouts/index.html` | Home page: hero with up to three calls to action, optional release facts, install one-liner and terminal session (or an illustration), optional Diátaxis tiles and popular tasks, up to nine area cards that may link, and the closing band with the page body |
| `_layouts/doc.html` | Guide page: section sidebar, breadcrumb, eyebrow, headline, optional abstract, version badge and Markdown tools, body, optional See also, previous and next links, optional page footer, and an "On this page" list built from the headings |
| `_layouts/page.html`, `404.html` | Prose page (changelog, privacy) and the not-found page |
| `_layouts/partials/csp.html` | The Content-Security-Policy: own origin, plus `img_origin` for images |
| `_layouts/partials/sidebar.html` | The section sidebar: up to six groups of up to twelve links |
| `_layouts/styles.css`, `skeletonic.min.css` | Gallery token vocabulary (`--bg`, `--surface`, `--ink`, `--accent`, `--line`, ...) in light, dark and a Display P3 block, then components and print styles; Skeletonic CSS 3.0.0 core |
| `_layouts/theme-init.js`, `main.js` | Mode restore before first paint; mode control, menu toggle, measured masthead, search slot, the contents list, and the opt-in reader tools (copy buttons, Copy page, arrow-key paging) |

## Front matter

Every page carries the site's brand keys; leave a key empty and its element is left out. ssg has no site-wide template variables and no nested front matter, so keep the keys in one file and copy them into every page with a small script (one `key: value` line each), and mark the current links there too.

| Keys | Used for |
| --- | --- |
| `name`, `short_name`, `brand_label`, `logo`, `favicon`, `icon_apple`, `hreflang` | Brand in the header and footer, icons, the hreflang alternate |
| `site_description`, `org_type`, `org_name`, `org_url`, `copyright_year`, `licence_note`, `footer_note` | JSON-LD `WebSite` and author, footer copy |
| `slug_made_with`, `label_made_with` | Path (after the site root) and text of the footer credit link; they default to `made-with-static-site-generator/` and "Made with Static Site Generator" |
| `img_origin` | The one extra origin the CSP allows for images (an image CDN) |
| `og_image`, `og_image_width`, `og_image_height`, `og_image_alt` | Absolute Open Graph and Twitter image |
| `nav_1_label` ... `nav_6_label`, `nav_N_url`, `nav_N_cur`, `nav_N_external` | Top-bar links; `nav_N_cur` is ` aria-current="true"` on the current section's link; `nav_N_external: true` marks an off-site link, which then carries `rel="noopener noreferrer"` |
| `nav_cta_label`, `nav_cta_url` | One primary action at the end of the top-bar links (the sample: Install) |
| `version_label`, `version_name`, `version_1_label` ... `version_4_label`, `version_N_url`, `version_N_cur` | The version menu, a `<details>` disclosure that works without JavaScript; `version_name` is the hidden lead-in of its accessible name. Show it only when versions differ |
| `repo_url`, `repo_label` | The source-code icon link and its accessible name |
| `foot_a_title`, `foot_a_1_label` ... `foot_a_6_url` (and `foot_b_*`, `foot_c_*`) | Footer link columns |
| `side_label`, `side_G_h`, `side_G_N_label`, `side_G_N_url`, `side_G_N_cur` | The guide sidebar: groups `G` = 1 to 6, links `N` = 1 to 12; `side_G_N_cur` is ` aria-current="page"` on the current page's link |
| `title`, `description`, `schema_type`, `headline`, `eyebrow`, `section`, `section_href`, `prev_href`, `prev_label`, `next_href`, `next_label` | Per-page head, heading, breadcrumb and pager |
| `abstract`, `applies_to` | The one-sentence summary under the headline, and the version badge (`applies_to` also turns on the row holding the Markdown tools) |
| `markdown_url`, `markdown_label`, `markdown_copy_label`, `markdown_copied_label` | The page's Markdown copy: a `rel="alternate"` link in the head, a "View as Markdown" link, and a "Copy page" button that main.js adds beside it |
| `llms_url` | A `rel="describedby"` link to the site's `llms.txt` |
| `copy_code` | Any value adds a Copy button to each code block of the page |
| `see_also_h`, `see_1_label` ... `see_4_label`, `see_N_url` | The See also list after the body |
| `updated`, `updated_iso`, `updated_label`, `edit_url`, `edit_label`, `issue_url`, `issue_label` | The page footer: last-updated date, edit and report links; `updated_iso` is also the JSON-LD `dateModified` |
| `kbd_help`, `kbd_search`, `kbd_prev`, `kbd_next` | The keyboard-shortcut list in the page footer; when present, the left and right arrow keys open the previous and next page |
| `crumb_ld`, `section_path` | Any `crumb_ld` value adds a JSON-LD `BreadcrumbList`; `section_path` (such as `guides/`, no leading slash) adds the section between home and the page |
| `hero_name`, `hero_text`, `tagline`, `cta_1_label` ... `cta_3_url`, `hero_image` (+ `_width`, `_height`, `_alt`) | The home hero |
| `meta_version`, `meta_version_label`, `meta_requires`, `meta_requires_label`, `meta_updated`, `meta_updated_label`, `meta_updated_iso` | Release facts under the hero text |
| `install_label`, `install_cmd` | The install one-liner, with a Copy button |
| `term_title`, `term_1` ... `term_8`, `term_N_in` | A terminal session shown as text in place of the hero image; `term_N_in` marks a typed command |
| `paths_h`, `paths_lead`, `path_1_kind` ... `path_4_kind`, `path_N_title`, `path_N_details`, `path_N_url` | The four Diátaxis tiles; the first is the large tile |
| `tasks_h`, `task_1_label` ... `task_6_label`, `task_N_url` | Popular tasks |
| `features_h`, `f1_icon` ... `f9_details`, `fN_url`, `banner_h`, `banner_image` (+ `_width`, `_height`), `banner_alt`, `banner_caption` | Area cards (a card whose `fN_url` is set links its title) and the closing band |

Guide pages can use three callout blocks, `<div class="callout callout-tip|callout-warning|callout-danger" role="note">`, whose kind is carried by a bold first line as well as by colour, and a closing `<p class="verified-on">` line.

## Markdown copies and llms.txt

`tools/export_markdown.py` writes a Markdown copy of every page that sets `markdown_url`, plus `llms.txt` (in the [llmstxt.org](https://llmstxt.org/) shape: a title, a summary and one link list per part) and `llms-full.txt`, under `assets/_root/`, which the build publishes at the site root. Run it after editing a guide page and commit the result. Google says it does not use these files for Search; they are there for assistants and agents that read documentation.

## Sample content

`content/` is the manual for Sablo, a fictional command-line tool that snapshots a project folder, at example.com: a home page, a landing page and pages for each of the four parts (fourteen guide pages in all), a changelog in Keep a Changelog form, a privacy page and a 404. Sablo, its commands, version numbers and output are invented for the sample, and the pages say so. The sample has no logo or hero image.

## Accessibility

- AAA contrast in light, dark and the system mode, measured from rendered pixels.
- Every target at least 44 by 44 CSS px; the mode control names its state ("Colour theme: Dark").
- Reflows at 320 px: grids collapse to one column, the sidebar follows the article, and code blocks wrap rather than scroll.
- Keyboard shortcuts use only Ctrl or ⌘ with K (search) and the arrow keys (pager), never a single character, so nothing fires while typing (WCAG 2.1.4).
- The translucent top bar falls back to a solid one without `backdrop-filter`, with Reduce Transparency and with Increase Contrast.
- `prefers-reduced-motion`, `prefers-contrast`, `forced-colors` and print styles; printing gives black text on white with the page chrome removed.

## Fidelity gate

A site using these layouts checks this repository out at a pinned commit in CI and fails when its `_layouts/` differ from `themes/manual/_layouts/`. Change the layouts here first, then run `make theme-sync` in the site and bump its pin. Every key added in this release is optional: a site that sets none of them renders as before, apart from the restyled type scale, widths, buttons, cards and top bar.
