# Consulting

A theme for an independent consultant or a small advisory practice. The home page answers a buyer's questions in order: who it is for and what changes (hero), whom the practice serves, three services with a fixed scope, proof drawn from a sample deliverable rather than invented logos or quotes, how an engagement runs, who does the work, an FAQ on fees and logistics, and one booking path repeated in the masthead, the hero and the closing band. Research notes keep their share actions and print QR citation box. WCAG AAA light and dark tokens throughout.

- **Demo:** <https://themes.static-site-generator.com/consulting/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.67+ (built and gated with 0.0.77)
- **Category:** Portfolio

The layouts are anonymous: every brand string, monogram, portrait path, social link, CSP connect host and copyright holder comes from front matter, so a live site keeps its `_layouts/` byte-identical to `themes/consulting/_layouts/`.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | Document shell, CSP, Open Graph, icons, feeds, JSON-LD (`WebSite`, `Person`, `Article`, `BreadcrumbList`, `WebPage`), header, main, footer |
| `_layouts/header.html` | Translucent sticky top bar (glass inside `@supports`, opaque by default): monogram + wordmark, five navigation links and a contact slot that becomes a booking button when `nav_cta_label` is set, SSG search trigger slot, language switcher and three-state colour mode control |
| `_layouts/footer.html` | Copyright line, localized RSS, sitemap, `LLMs.txt`, accessibility and privacy links, optional maker credit and SSG link |
| `_layouts/index.html` | Split 12-column portrait hero (CTA targets from `cta_primary_slug` and `cta_secondary_slug`, optional `hero_note`) + full-bleed sections rendered from Markdown body |
| `_layouts/studio.html` | Square studio hero + agent or capability cards |
| `_layouts/page.html`, `about.html` | Narrow editorial hero + full-bleed sections |
| `_layouts/articles.html` | Research notes index grid |
| `_layouts/article.html` | Long-form article with author byline, auto-injected share/copy/PDF bar, optional TOC and print QR citation block |
| `_layouts/trust.html` | Policy and governance prose layout |
| `_layouts/contact.html`, `thanks.html`, `404.html` | Contact intake form with honeypot and email-reveal fallback, confirmation page and 404 page |

## Optional front-matter keys (added 2026-12-20)

Every key below is optional. When a key is absent the layouts render exactly what they rendered before, so a live site that copies `_layouts/` byte for byte keeps its output until it opts in.

| Key | Effect | Fallback |
| --- | --- | --- |
| `nav_cta_label` | Turns the contact navigation item into a booking button with this label | `label_contact` as a plain link |
| `cta_primary_slug` | Target of the hero's primary button | `slug_projects` |
| `cta_secondary_slug` | Target of the hero's secondary button | `slug_notes` |
| `hero_note` | One line under the hero buttons (for example the call length) | nothing |
| `breadcrumb_name` | Adds a two-level `BreadcrumbList` to the page's JSON-LD | none on non-article pages |

The home page sections (`audience`, `offers`, `proof`, `process`, `about-strip`, `faq-section`, `contact-band closing`) are plain HTML in `content/index.md`, styled by `styles.css`; copy the markup to reuse them.
