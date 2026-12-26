# App

A theme for the website of a desktop app for Mac and Windows, in the manner of Apple's own app pages: one claim per section, the app's real window as the picture, and the facts a buyer needs (price, platforms, requirements, release notes, answers) before the closing download. English and French, light and dark.

The sample brand, App, is a fictional screen ruler. Its prices, versions, download links and package names are sample content.

![App screenshot](images/screenshot.png)

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | Shell: head, CSP, social tags, JSON-LD, header, main, footer |
| `_layouts/header.html` | Brand mark and name; Features, Pricing, Release notes and Support; language menu, search, mode control and the Download action |
| `_layouts/footer.html` | Brand and version, Product, Support and Company columns, fiction note, "Made with Static Site Generator" link |
| `_layouts/index.html` | Release pill, headline, two download buttons and the app window drawn in HTML and CSS; the sections below come from the page body |
| `_layouts/page.html`, `contact.html`, `404.html` | Reading page (release notes, about, privacy), support page with form, not-found page |
| `_layouts/styles.css`, `skeletonic.min.css` | Theme tokens and components over the Skeletonic core |

## Branding a site with front matter

The layouts read the page's own front matter only, so a site sets these keys on every page:

| Key | Used for |
| --- | --- |
| `name` | App name in the header, footer and structured data |
| `app_version`, `app_price`, `price_currency`, `app_summary` | The `CreativeWork` JSON-LD and the footer version tag. Once your app has real ratings or reviews, use `SoftwareApplication` with `aggregateRating` or `review`: Google needs one of them for an app result |
| `footer_desc`, `footer_note` | Footer description and the fiction or legal note |
| `nav_*`, `slug_notes`, `slug_support`, `slug_about`, `slug_privacy`, `cta_download` | Navigation labels and the paths of the inner pages |
| `copyright_year`, `label_demo_content` | Footer fine print |
| `breadcrumb_name` | Inner pages: adds a `BreadcrumbList` |
| `form_action`, `form_origin` | Support form endpoint and the origin the CSP allows for it |

The home hero (release pill, headline, download links, the window's labels and its caption) comes from front matter keys; see `content/index.md`. The sections below the hero (features, details, privacy, pricing, downloads, release, questions, closing download) are HTML in the page body, so each language can word them freely. Copy buttons are added by `main.js` to any `.cmd` block that has a `data-copy-label`.

## Build

From the repository root:

```sh
ssg build -f themes/app/ssg.toml
```

## Accessibility and resilience

- WCAG 2.2 AAA colour-token targets in light and dark schemes
- 44-by-44-pixel controls and visible keyboard focus
- the app window is decoration with a written caption for assistive technology
- reduced-motion, forced-colour, print, no-JavaScript and no-CSS fallbacks
- same-origin content security policy and no third-party requests

Automated checks are evidence for the tested pages and environments, not a permanent certification.

## Security

Every page carries one Content Security Policy, declared in `_layouts/base.html`:

```
default-src 'self'; base-uri 'none'; object-src 'none';
script-src 'self'; style-src 'self'; img-src 'self' data:;
font-src 'self'; connect-src 'self'; manifest-src 'self';
form-action 'self' {form_origin}
```

The contact page's form posts to `form_action`, and `form_origin` is the origin the policy allows it to post to. Both default to placeholders on `https://example.com`; point them at your own endpoint before you deploy.

## Licence

MIT, sample content included.
