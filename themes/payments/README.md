# Payments

A site-tier theme for a payments-infrastructure website: a network, a bank or a payment provider that moves money on ISO 20022. It follows the information architecture of an institutional financial network: a utility bar for audiences and service status, a grouped mega-menu, a statement hero on the ink with a payment tracker drawn in HTML, a path per audience, sample-labelled figures, a solutions bento, the message flow from `pain.001` to `camt.054`, the standards and regulatory timeline, service status and cut-offs, a developer band with a real API request and response, security evidence, news beside events, and a dense footer. Light and dark tokens are gated at WCAG 2.2 AAA.

- **Demo:** <https://themes.static-site-generator.com/payments/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site builds from these layouts and keeps its `_layouts/` byte-identical to `themes/payments/_layouts/`; everything that names the site lives in the site's own front matter and page bodies.

## Information architecture

A utility bar on wide screens names the four audiences (banks, payment providers, corporate treasuries, market infrastructures) and links service status, security and contact. Below it, six sections: **Solutions**, **Standards** and **Developers**, each with a full-width panel (a grid of tasks, a short list and one featured link), **Network**, **Insights** and **About**, then search and one call to action, "Talk to us". The footer, on the ink in both schemes, repeats them in five columns (Solutions, Standards, Developers, Trust, Company) beside a service-status link, above the legal line, the language menu and the colour and motion controls.

## Colour and type

Crisp institutional grounds and crimson accents form the core: `#111214` charcoal ink, `#99000c` deep crimson, `#db0011` signal red, `#ffffff` pure white and `#f2f3f5` cool platinum stone, paired with `#101318` obsidian bands. Light mode reads charcoal ink on crisp white and platinum; dark mode reads ice white on deep obsidian (`#0c0f14`). Links and buttons on light grounds use deep crimson (`8.01:1` on platinum, `8.75:1` white on crimson). Signal red never carries small text: it marks architectural rules, active indicators and the header's top edge, and fills the calls to action on the obsidian band, whose labels are large bold text (21.6px, 700), where AAA asks 4.5:1 and white on signal red gives 5.22:1. Text uses Skeletonic's system stack (`-apple-system, system-ui, "SF Pro Text", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif`; code `ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace`), so nothing is downloaded.

## Proportion

One ratio, phi (1.618), runs the stylesheet:

| Token | Values |
| --- | --- |
| `--space-3xs` to `--space-2xl` | 0.382, 0.618, 1, 1.618, 2.618, 4.236, 6.854rem: the only margins, gaps and paddings |
| `--fs--1` to `--fs-5` | 17px body times the square root of phi to the power -1 to 5 (0.786, 1, 1.272, 1.618, 2.058, 2.618, 3.33) |
| `--measure`, `--wide` | 41.5rem reading measure; 67.15rem (measure times phi) for the header, every band and the footer |
| Splits | `.split` is 61.8 / 38.2, `.split-flip` the reverse; the article and its Contents rail use the same split |

Body line height is 1.618, headings 1.1 to 1.236.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the Solutions, Standards and Developers panels; footer with the credit link, language menu, colour and motion controls |
| `_layouts/index.html` | The home page: an optional dated ribbon, then the page body |
| `_layouts/hub.html` | A section front: breadcrumb hero with up to two calls to action, then bands written in the page body |
| `_layouts/page.html` | A reading page: the article at the measure with a Contents rail |
| `_layouts/contact.html` | Routes per audience (page body), then the form and the security route |
| `_layouts/try.html` | The browser sandbox: guidance rail, file input, findings table and XML output |
| `_layouts/404.html` | The not-found page |
| `_layouts/styles.css`, `main.js`, `payments-prism.js`, `theme-init.js` | The stylesheet and the scripts: navigation panels and mode control; Contents rail, current-page marks and the motion control; theme before first paint |

The home page and the section fronts are composed in their Markdown bodies from the stylesheet's components, so a site rewrites them without touching a layout:

| Component | Markup |
| --- | --- |
| Hero with product visual | `section.hero.band > .split > .hero-copy` + `.hero-media` (an optional `img.hero-photo`, then `figure.tracker` with `.tracker-steps > .tracker-step`) |
| Audience paths | `ul.paths > li.path` (an image, then `.path-body` with a linked `h3`) |
| Service status | `.status-board` with `ul.status-list` (`.status-state`, `.is-planned`) or `ul.cutoffs` |
| News and events | `ul.news-grid > .card` (`.card-image` with `.card-media`) and `ol.events > li.event` (`time.event-date`) |
| Figures | `dl.stats > .stat`, with a `.sample-note` while they are samples |
| Bento | `ul.bento > li.tile` (`.tile-wide`, `.tile-feature`; `.bento-4` for four across) |
| Message flow | `ol.flow > .flow-node` and `.flow-link` |
| Timeline | `ol.timeline[data-timeline] > .milestone` (past and next marked by date) |
| Code | `figure.code-window` with optional `[data-tabs]` request and response tabs and a copy button |
| Reach | `ul.reach > li.region` with currency chips and a cut-off list |
| Cards, routes, steps, FAQ | `ul.cards > .card`, `.audience`, `ol.steps`, `.faq details` |
| Deep band | `section.band`, on the ink in both schemes, with `.closing` for the final call |

Icons are beonux web glyphs, inlined without their `<title>` and hidden from assistive technology.

## Front matter a site sets to brand it

The layouts read only the page's own front matter, so the site-wide keys go on every page.

Every page:

| Key | Used for |
| --- | --- |
| `brand_name` | Logo text and accessible names, feed titles, JSON-LD `WebSite` name |
| `brand_url` | JSON-LD `WebSite` `@id` and `url`, and the breadcrumb's first item |
| `og_image`, `og_image_width`, `og_image_height` | Social card; the meta tags are omitted when `og_image` is unset |
| `brand_icon` | Favicon and touch icon; the theme mark is used when unset |
| `form_origin` | Added to the CSP `form-action` |
| `csp_script_origins`, `csp_frame_origins`, `csp_connect_origins` | Optional extra CSP origins |
| `storage_prefix` | Prefix of the saved-pages key in local storage (`<prefix>:bookmarks`) |
| `analytics_script`, `analytics_token`, `events_script` | Optional analytics scripts; nothing loads when unset |
| `repo_url`, `repo_label` | Optional source-code link in the footer |
| `footer_note` (HTML), `footer_independence`, `footer_origin` | Optional footer lines |
| `slug_made_with`, `label_made_with` | Path and text of the footer credit link; they default to `made-with-static-site-generator/` and "Made with Static Site Generator" |

Section fronts and reading pages: `eyebrow`, `subtitle`, and optionally `headline` (the h1, else `title`), `crumb` (the breadcrumb label, else `title`), `parent_url` and `parent_label` (a middle breadcrumb), `hero_cta_url`, `hero_cta_label`, `hero_cta2_url`, `hero_cta2_label` (hub only).

Home page (`layout: index`): `ribbon_html`, `ribbon_expires`.

Sandbox (`layout: try`): `network_note`, `sample_prefix`, `package_name`, and optionally `source_url` `corpus_manifest` (the path of an example-corpus manifest such as `corpus/try-samples.json`, whose scenarios join the sample menu) and `service_worker` (the path of an offline worker the site ships, such as `sw.js`; none is registered when unset).

Contact (`layout: contact`): `form_action`, `form_subject`, `form_note` (HTML), `security_url`, and optionally `recaptcha_sitekey` and `form_script`.

## Sample content

Payments is a sample brand. Every figure, corridor, cut-off, service status, event and payment on the demo is marked "Sample" where it appears; the photographs come from cloudcdn.pro stocks; the ISO 20022 message names, the status codes and the regulatory dates are real. The site ships in two languages: English at the root and a complete French edition under `content/fr/`, with translated slugs, each page paired with its English original by `translation_key` (the generator writes the hreflang alternates from it, and the footer's language menu switches between the two). The chrome's French strings live in `_layouts/partials/header-fr.html`, `footer-fr.html`, `contact-form-fr.html` and `try-tool-fr.html`, chosen by `lang_fr` in front matter, and the shorter labels (breadcrumb, review date, save button, skip link) in each French page's front matter; the sandbox's runtime messages come from the page's `#try-i18n` table. `assets/_root/` holds the sandbox scripts, three sample CSV files and a sample `security.txt`.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/payments/` (`scripts/rebase_links.py`); the sandbox scripts resolve their own URLs from the script's address.
- **The sandbox's verdicts need a runtime.** `/try/` reads and parses a file on the device, then loads a Python runtime and the validation library that a site ships beside its pages under `/pyodide/`. The theme does not carry them, so on the demo the page says plainly that no verdict can be given there.
- **Contents rail by script.** `payments-prism.js` builds the heading anchors and the Contents rail when the page loads, because ssg has no table-of-contents step a layout can call.
- **Flags.** The regional cards use the beonux map-marker glyph; beonux flags can replace it once they are published on CloudCDN.
