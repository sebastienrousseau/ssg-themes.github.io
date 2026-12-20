# Passphrase

A gallery theme for an open-source password-generator tool: a working in-browser generator (random passwords, Diceware passphrases, long keys and honeyword decoys), a live entropy and search-space readout, a section on each mode, a command-line panel and an FAQ, in English and French.

![Passphrase screenshot](images/screenshot.png)

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | Shell: head, CSP, social tags, JSON-LD (`WebSite`, `WebPage`), header, main, footer |
| `_layouts/header.html` | Brand, primary navigation, search slot, optional source link, mode control |
| `_layouts/footer.html` | Brand, tagline, feature and project links, footer note, SSG and Skeletonic credit |
| `_layouts/index.html` | The generator console and the product sections |
| `_layouts/page.html`, `contact.html`, `404.html` | Text page, contact form, not-found page |
| `_layouts/main.js` | Generator, entropy readout, tabs, FAQ, copy buttons, mode control |
| `_layouts/styles.css`, `skeletonic.min.css` | Theme tokens and components over the Skeletonic core |

## Branding a site with front matter

The layouts read the page's own front matter only, so a site sets these keys on every page:

| Key | Used for |
| --- | --- |
| `brand_name` | Header and footer brand |
| `brand_badge` | Optional badge beside the brand name (for example a release label) |
| `repo_url`, `repo_label` | Optional source link in the header, footer and closing section |
| `package_url`, `releases_url`, `docs_url` | Optional package, releases and documentation links |
| `security_url`, `license_url` | Optional security policy and licence links in the footer |
| `cli_command` | The command shown and copied in the command-line panel |
| `footer_tagline`, `footer_note` | Footer description and the fine-print line |
| `form_action`, `form_origin` | Contact form endpoint and the origin the CSP allows for it |

Links whose key is unset are left out. The sample points every link at example.com.

Every visible string in the header, footer and home page comes from front matter too: `pp_nav_*` and `pp_foot_*` keys on every page, and `pp_*` keys on the home page, so each language edition carries its own words. The generator's live readout (strength labels and explainers written by `main.js`) is still English only.

## Diceware wordlist

`wordlist/eff_large_wordlist.txt` is the source list (the EFF large wordlist, published by the Electronic Frontier Foundation under CC BY 3.0 US). `main.js` carries it packed as `WORDS_PACKED`, so a passphrase needs no network request, and `make check-wordlist` fails unless the page's decoder reproduces the source file byte for byte.

## Build

From the repository root:

```sh
ssg build -f themes/passphrase/ssg.toml
```

## Accessibility and resilience

- WCAG 2.2 AAA colour-token targets in light and dark schemes
- 44-by-44-pixel controls and visible keyboard focus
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

## Licence

MIT, sample content included. The bundled wordlist keeps its own CC BY 3.0 US licence.
