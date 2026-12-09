# Relay

A gallery theme for MCP servers, connectors and the verification tools around them. It presents a technical check as a readable verdict, a severity ledger and an inspectable evidence trail, in English and French.

![Relay screenshot](images/screenshot.png)

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | Shell: head, CSP, social tags, JSON-LD, header, main, footer |
| `_layouts/header.html` | Brand mark and name, navigation, language menu, mode control |
| `_layouts/footer.html` | Brand, footer note, links, contact address, SSG and Skeletonic credit |
| `_layouts/index.html` | Readout hero, metrics, reasons, severity ledger, request evidence, method phases, report |
| `_layouts/page.html`, `contact.html`, `404.html` | Text page, contact form, not-found page |
| `_layouts/styles.css`, `skeletonic.min.css` | Theme tokens and components over the Skeletonic core |

## Branding a site with front matter

The layouts read the page's own front matter only, so a site sets these keys on every page:

| Key | Used for |
| --- | --- |
| `name`, `brand_mark` | Brand name and the one-letter mark in the header and footer |
| `footer_note` | Footer tagline |
| `contact_email` | Optional contact address in the footer |
| `copyright_year`, `label_demo_content` | Footer fine print |
| `theme_style`, `theme_colour` | Body class (`style-relay`) and the browser theme colour |
| `form_action`, `form_origin` | Contact form endpoint and the origin the CSP allows for it |

The home page copy (readout, metrics, reasons, ledger, evidence, phases, report) also comes from front matter keys; see `content/index.md`. Every figure in the sample is illustrative.

## Build

From the repository root:

```sh
ssg build -f themes/relay/ssg.toml
```

## Accessibility and resilience

- WCAG 2.2 AAA colour-token targets in light and dark schemes
- 44-by-44-pixel controls and visible keyboard focus
- semantic tables with scrollable-region labelling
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
