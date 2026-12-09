# Syntax

A product-site theme for a parser library with an in-browser playground. A banner-led home page with an install line and a trust strip, documentation-style content pages, release notes, shell sessions that type themselves out in terminal chrome, and a playground page that runs an engine module (your library's WebAssembly build) inside the visitor's tab. Indigo accent, light and dark modes at WCAG AAA, Display P3 on wide-gamut screens, and no webfont.

- **Demo:** <https://themes.static-site-generator.com/syntax/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. These are the production layouts of a live site, kept byte-identical to it by that site's CI; every brand string comes from front matter, so the layouts name no product.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, structured data, `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html` | Brand, primary navigation, search slot and the System / Light / Dark mode control |
| `_layouts/footer.html` | Six link columns, the three assurance statements and the legal line |
| `_layouts/index.html` | Home: banner, install line, trust strip, then the page's own sections |
| `_layouts/page.html` | Content pages and release notes under a banner |
| `_layouts/playground.html` | The playground: editor, result panel and the engine controls |
| `_layouts/404.html` | Not found |
| `_layouts/styles.css` | Tokens (light, dark, Display P3), layout and components |
| `_layouts/theme-init.js`, `main.js` | Mode before first paint; navigation, search docking and the mode control |
| `_layouts/terminal.js` | Wraps `console` code blocks in terminal chrome and types them out |
| `_layouts/playground.js` | Loads the engine on first use and wires the playground buttons |

## Front matter

ssg passes page front matter, not config keys, to templates, so the site-wide values sit in every page. Keep them in one file and write them into each page with a script (the site this theme comes from does exactly that).

| Key | Used for |
| --- | --- |
| `name`, `short_name` | Brand text, JSON-LD, the terminal window title |
| `logo`, `hero_art` | The header mark and the home page's corner mark (image URLs) |
| `favicon`, `touch_icon`, `social_image` | Icons and the 1200x630 Open Graph card (absolute URL); empty omits the tag |
| `image_origin` | One extra host allowed in the CSP `img-src`; empty keeps images same-origin |
| `org_description`, `repo_url` | JSON-LD Organization |
| `repo_url`, `package_url`, `api_url`, `manual_url` | Footer project links; empty drops the link |
| `foot_link_1_label` ... `foot_link_5_label`, `foot_link_N_url` | Up to five more footer project links, after Releases; a link appears only when its label is set |
| `owner`, `owner_url`, `release`, `licence`, `legal_note`, `copyright_year` | The legal line |
| `assurance_*_title`, `assurance_*` | The three footer statements (data, input, licence) |
| `eyebrow`, `headline`, `lead` | Every page's masthead |
| `banner`, `banner_alt` | Optional banner photograph: `images/banners/<banner>-640.webp` and `-1280.webp` |
| `install`, `trust_1` to `trust_4` | Home: the install command and the trust strip (raw HTML allowed) |
| `nav_<section>` | Marks the current navigation item |
| `playground_engine`, `playground_examples`, `playground_engine_name`, `playground_format` | Playground: engine module and examples (paths relative to the site root), and the names shown |

## Home page sections

`index.html` renders the masthead, then the page body. The sample `content/index.md` builds the rest from raw HTML sections using these classes: `pillars` / `pillar`, `lineup` / `lineup-item`, `chapter` (with `chapter-reverse` and `chapter-code`), `usecases` / `usecase`, `bento` with `card`, and `cta-band`. Markdown between two HTML blocks renders as prose.

## Playground engine

Any ES module works whose default export initialises the engine (returning a promise) and which exports `parseJson(text)` and `stringify(value)`. The sample ships `assets/_root/playground/engine.js`, a small INI parser, so the page runs out of the box; point `playground_engine` at your WebAssembly loader instead. The engine is fetched only when the visitor first presses a button, and only on the playground page. The CSP allows `'wasm-unsafe-eval'` for it.

## Known limits

- **Root-only.** Links in the sample content are root-absolute, as on the live site. The gallery build re-bases them onto `/syntax/` (`scripts/rebase_links.py`).
- **English only.** The layouts' fixed labels (navigation, footer headings) are English.
- **Banners are local.** Banner photographs are read from `images/banners/` on the site's own origin; the sample uses none.
