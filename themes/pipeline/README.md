# Pipeline

A documentation theme for a content pipeline, static site generator or
developer library. One base layout with a sticky glass top bar (search slot
and a three-way colour mode), a hero home page with a terminal panel,
documentation pages with breadcrumbs, a filterable FAQ, a contact form, an
offline page and a 404, on light and dark lilac tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/pipeline/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Category:** Documentation

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, Open Graph, JSON-LD (`SoftwareApplication`, `WebSite`, `WebPage`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the search slot and mode control; footer with the site's links, licence line and the SSG credit |
| `_layouts/index.html` | Home page: the page's own Markdown and HTML sections |
| `_layouts/page.html`, `contact.html`, `faqs.html` | Documentation page with breadcrumb, eyebrow, headline and lead |
| `_layouts/404.html`, `offline.html` | Not-found and offline pages, marked `noindex` |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components; the Skeletonic CSS core |
| `_layouts/main.js`, `theme-init.js` | Colour mode, navigation drawer, search placement and the FAQ filter |

## Your brand lives in your content

The layouts name no site, person or host. Every page's front matter
carries the brand; copy the block from `content/index.md`:

| Key | Used for |
| --- | --- |
| `name` | Site name in the top bar, footer, Open Graph and JSON-LD |
| `logo` | Logo and SVG favicon URL (a `data:` URI in the samples) |
| `favicon_ico`, `touch_icon` | Optional ICO favicon and Apple touch icon URLs |
| `banner` | Open Graph and Twitter card image |
| `author`, `author_url`, `copyright_year`, `licence_note` | Footer copyright line and JSON-LD author |
| `tagline`, `license_url` | Footer description and JSON-LD |
| `img_origin` | Extra host allowed by the CSP `img-src` (for example your image CDN), or empty |
| `form_origin` | Contact form endpoint allowed by `form-action` and `connect-src`, or empty |
| `og_locale`, `language` | Locale metadata |

Pages also set `title`, `description`, `eyebrow`, `headline`, `lead`,
`permalink` and `layout`. `content/content.schema.toml` makes the
generator fail the build when a page misses a field the layouts print.

## Accessibility

Text meets 7:1 in both colour schemes, targets are at least 44 by 44
pixels, code blocks wrap rather than scroll so every page reflows at 320
pixels, and the mode control announces its state in its name.

## Known limits

- **English only.** The samples are single-language.
- **Navigation labels in the layouts.** The top bar and footer link to
  fixed page slugs (`getting-started/`, `formats/`, `architecture/`,
  `benchmarks/`, `faqs/`, `api/`, `use-cases/`, `security/`,
  `contributing/`, `contact/`, `about/`, `changelog/`, `accessibility/`,
  `privacy/`, `terms/`); keep those pages or edit the partials.
