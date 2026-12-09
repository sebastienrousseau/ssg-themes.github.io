# Changelog

## [1.0.0] - Unreleased

### Added

- Scaffold: a documentation site for a CSS framework published in many languages, with a glass top bar, centred page headings over one raised content card, a contact form, a thank-you page, an offline page and a 404.
- Anonymous layouts: the site name, logo, icons, navigation, footer links, interface labels, copyright holder, CSP origins and software facts are front matter, and internal links use `{{site_path}}`.
- `text_dir` front matter sets `dir="rtl"` for right-to-left pages; spacing uses logical properties so layouts mirror.
- A contact form whose action and every label are front matter, so it can be translated.
- `extra_css` and `extra_css_2` let a site load its own stylesheets around the theme's, from its own origin.
- Sample content for a generic CSS framework at example.com in English and French, MIT-licensed like the layouts.

### Accessibility

- AAA contrast for text and links in light, dark and system modes; the mode control names its state ("Colour theme: Dark").
- Every navigation, footer, button and form target is at least 44 by 44 CSS px.
- Code blocks and tables wrap at 320 px rather than scrolling the page.
- `prefers-reduced-motion`, `forced-colors` and print styles.
