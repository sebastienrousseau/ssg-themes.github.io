# Generator

A gallery theme for a single-purpose online generator tool. The tool is the hero: a working passphrase and password generator sits above the fold and produces a result the moment the page loads, with no account. Below it the page explains the method, the privacy model, preset uses and common questions, in English and French. The sample brand, Generator, is fictional.

![Generator screenshot](images/screenshot.png)

## Page structure

1. **Tool.** One-line H1 and subline, then the generator: a Passphrase or Password switch, the result, one primary action (Generate), Copy, a strength bar with the figure in bits, and the options for the current mode.
2. **How it works.** Bento tiles for the random source (with the real call), rejection sampling, the strength sum and the paper-and-dice method.
3. **Privacy.** What happens to a result: no request, nothing saved, no trackers, open source.
4. **Uses.** Four presets (password manager, computer login, Wi-Fi, API token) that set the generator and draw a new result.
5. **FAQ.** Native `<details>` disclosures, so every answer opens without JavaScript.
6. **Closing.** Repeats the primary action.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | Shell: head, CSP, social tags, JSON-LD (`WebSite`, `WebPage`), header, main, footer |
| `_layouts/header.html` | Theme mark and brand, five section links, search, language link, colour-mode control |
| `_layouts/footer.html` | Brand, tagline, tool, project and legal columns, word-list credit, fine print |
| `_layouts/index.html` | The generator and the sections above |
| `_layouts/page.html`, `contact.html`, `404.html` | Text page, contact form, not-found page |
| `_layouts/main.js` | Menu, colour mode, search docking, the packed word list and the generator |
| `_layouts/styles.css`, `skeletonic.min.css` | Theme tokens and components over the Skeletonic core |

## Front matter

The layouts read each page's own front matter, so every visible string, the generator's live readout included, comes from the page and each language edition carries its own words.

| Keys | Used for |
| --- | --- |
| `brand_name`, `brand_badge` | Header and footer brand, optional badge |
| `nav_*`, `foot_*`, `label_theme*`, `label_skip` | Header, footer and control labels (same on every page of a locale) |
| `lang_code`, `lang_change`, `label_langs`, `en_current`, `fr_current` | The header's language selector (`_layouts/partials/lang-switch.html`, shared by every theme): the current code, its labels, and `' aria-current="true"'` on the page's own language |
| `repo_url`, `releases_url`, `security_url`, `license_url` | Optional project links; unset links are left out |
| `t_*` (home page) | Tool labels, section copy and FAQ |
| `t_js_*` (home page) | Strings `main.js` writes: units, strength labels, announcements, decimal and grouping marks |
| `footer_tagline`, `footer_note` | Footer description and fine print |
| `form_action`, `form_origin` | Contact form endpoint and the origin the CSP allows for it |

The sample points every project link at example.com.

## Generator behaviour

- Every pick uses `crypto.getRandomValues` with rejection sampling, so each word or character is equally likely.
- Strength is picks × log₂(choices): 12.9 bits per word; for passwords it depends on the sets ticked (90 characters with all four).
- Separators and capitals are shown as formatting choices and add no strength.
- Without JavaScript the controls step aside and the page points to the dice method; nothing fake is shown as a result.
- Keyboard: the mode switch is a radio group (arrow keys), sliders and checkboxes are native, and a preset moves focus to the new result. Generate, copy and preset actions are announced through a polite live region.

## Diceware word list

`wordlist/eff_large_wordlist.txt` is the source list (the EFF large wordlist, published by the Electronic Frontier Foundation under CC BY 3.0 US, credited in the footer and FAQ). `main.js` carries it packed as `WORDS_PACKED`, so a passphrase needs no network request, and `make check-wordlist` fails unless the page's decoder reproduces the source file byte for byte.

## Build

From the repository root:

```sh
ssg build -f themes/generator/ssg.toml
```

## Accessibility and resilience

- WCAG 2.2 AAA colour-token targets in light and dark schemes
- 44-by-44-pixel controls and visible keyboard focus
- reduced-motion, reduced-transparency, forced-colour, print, no-JavaScript and no-CSS fallbacks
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

MIT, sample content included. The bundled word list keeps its own CC BY 3.0 US licence.
