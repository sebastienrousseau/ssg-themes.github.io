# Consulting

An executive advisory, studio and research-note portfolio theme: a translucent sticky masthead, a split portrait hero, alternating full-bleed practice, project and speaking-timeline bands, long-form research notes with share actions and a print QR citation box, and a progressive contact intake form, on WCAG AAA light and dark tokens.

- **Demo:** <https://themes.static-site-generator.com/consulting/>
- **Licence:** MIT, layouts and sample content alike
- **Requires:** ssg 0.0.67+ (built and gated with 0.0.77)
- **Category:** Portfolio

The layouts are anonymous: every brand string, monogram, portrait path, social link, CSP connect host and copyright holder comes from front matter, so a live site keeps its `_layouts/` byte-identical to `themes/consulting/_layouts/`.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | Document shell, CSP, Open Graph, icons, feeds, JSON-LD (`WebSite`, `Person`, `Article`, `BreadcrumbList`, `WebPage`), header, main, footer |
| `_layouts/header.html` | Translucent sticky top bar: monogram + wordmark, six navigation links, SSG search trigger slot, language switcher and three-state colour mode control |
| `_layouts/footer.html` | Copyright line, localized RSS, sitemap, `LLMs.txt`, accessibility and privacy links, optional maker credit and SSG link |
| `_layouts/index.html` | Split 12-column portrait hero + full-bleed sections rendered from Markdown body |
| `_layouts/studio.html` | Square studio hero + agent or capability cards |
| `_layouts/page.html`, `about.html` | Narrow editorial hero + full-bleed sections |
| `_layouts/articles.html` | Research notes index grid |
| `_layouts/article.html` | Long-form article with author byline, auto-injected share/copy/PDF bar, optional TOC and print QR citation block |
| `_layouts/trust.html` | Policy and governance prose layout |
| `_layouts/contact.html`, `thanks.html`, `404.html` | Contact intake form with honeypot and email-reveal fallback, confirmation page and 404 page |
