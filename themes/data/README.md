# Data

A product-site theme for an in-browser app and validator, on the PRISM
design: a mega-menu top bar with a Developers panel, a product home page
(hero, notice band, four audience tiles, four measured figures and an
about briefing), a three-column **workspace** (sources, one input that
works out what was pasted, exports), a tabbed **playground**, a notice
page with a countdown, a contact form, long-form content pages and a
404, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/data/>
- **Licence:** MIT, sample content and sample app included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site builds from these layouts and keeps
  its own brand and its own app in its own front matter and files,
  never in the theme.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP (images from `image_origin`, form posts to `form_host`, `'wasm-unsafe-eval'` for a WebAssembly engine), JSON-LD (`WebSite`, `Organization`, `WebPage`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the Developers panel, the search slot and the app button; footer with five link columns, three assurance lines, the legal line and the mode and motion controls |
| `_layouts/index.html` | The product home page |
| `_layouts/workspace.html` | The workspace: Sources, Ask and Studio columns, then the page's prose |
| `_layouts/playground.html` | Three tools behind tabs (generate, look up, summarise), then the page's prose |
| `_layouts/deadline.html` | A notice page: a countdown band under the masthead, then the prose |
| `_layouts/contact.html` | A contact form posting to `form_action`, with a honeypot and no CAPTCHA script |
| `_layouts/page.html`, `404.html` | A content page with a "Save page" bookmark button, and the not-found page |
| `_layouts/styles.css`, `main.js`, `theme-init.js` | The PRISM design's stylesheet and scripts |
| `_layouts/data-prism.css`, `data-prism.js` | The product-site components layered on the PRISM design (copy buttons, tables, heading anchors, bookmarks) |
| `_layouts/components.css` | Status colours, terminal sessions, the notice band and countdown, the contact form, metric tiles and the footer assurance |
| `_layouts/workspace.css`, `playground.css` | The two app frames, loaded only on the pages that set `nav_workspace` or `nav_playground` |
| `_layouts/terminal.js` | Wraps `console` code blocks in terminal chrome titled with `short_name` |

`content/` holds English sample pages for a fictional app ("Data"), and
`content/fr/` their French editions with translated slugs.
`assets/_root/` holds the files the layouts load from the site root: a sample
`security.txt`, and the sample app in `app/`. The only image, the social
card, loads from cloudcdn.pro.

## Bringing your own app

The workspace and the playground are frames: their labels come from
front matter and their behaviour from up to five scripts the page names
in `app_script_1` to `app_script_5`, loaded with `defer` in that order
(for example a WebAssembly runtime shim, then the app). Serve them from
your site root, outside `_layouts/`. The sample app is
`/app/workspace-demo.js` and `/app/playground-demo.js`.

The workspace app owns `#ws-input`, `#ws-go`, `#ws-intent`,
`#ws-answer`, `#ws-sources`, `#ws-studio`, `#ws-status` and the
`[data-ws-example]` buttons; with `ws_catalogue` set, also `#cat-pick`,
`#cat-forget` and `#cat-status`. The playground app owns the
`[role=tab]` buttons (each `aria-controls` its panel), `#status`,
`#gen-type`, `#gen-preset`, `#gen-amount`, `#gen-go`, `#gen-out`,
`#codes-q`, `#codes-go`, `#codes-out` and `#stats-out`.

## Two languages

English is served at the root and French under `/fr/` (`[i18n]` in
`ssg.toml`). Each page names its counterpart in `path_en` and `path_fr`
(the layout writes the `en-GB`, `fr-FR` and `x-default` alternates from
them, as the slugs differ) and shares a `translation_key` with it. Every
string the layouts show comes from front matter: `label_*`, `lang_*`,
`en_current`, `fr_current`, `home_rel` ("" or "fr/") and the `slug_*`
keys that build the header, footer and breadcrumb links. The sample apps
read their strings from `data-t-*` attributes the layouts fill from
`ws_t_*` and `pg_t_*`, and format numbers and lists with `Intl` in the
page's language. Write French no-break spaces in front matter as `&#160;`
and `&#8239;`: the generator turns the raw characters into plain spaces.

## Branding a site

The layouts carry no names, domains or links of their own. The template
engine only sees a page's own front matter, so a site sets these keys on
every page (keep them in one file and write them into each page with a
script):

| Key | Used for |
| --- | --- |
| `brand_name`, `short_name` | Header wordmark, feed titles, JSON-LD names, the terminal title |
| `site_origin` | JSON-LD `@id` and `url` prefix, without a trailing slash |
| `image_origin`, `form_host` | The one extra host the CSP allows for images, and for form posts |
| `social_image`, `social_image_alt`, `logo_url` | `og:image`, `twitter:image`, their alt text, and the JSON-LD logo |
| `icon_url`, `touch_icon_url` | Optional SVG favicon and Apple touch icon; omitted when empty |
| `org_description`, `repo_url` | The JSON-LD organisation; `repo_url` is also the home page's source link |
| `cta_label` | The header button to `/workspace/`, and the 404 page's second link |
| `panel1_url`, `panel1_title`, `panel1_desc` (to `panel4_*`) | The four Developers panel entries |
| `footer1_title`, `footer1_links` (to `footer5_*`) | The footer columns; `*_links` is raw `<li>` HTML |
| `assurance1` to `assurance3` | The footer assurance lines (raw HTML) |
| `footer_status`, `copyright_year`, `copyright_url`, `copyright_holder`, `legal_note` | The footer status, copyright and legal lines; `legal_note` is raw HTML |
| `form_origin` | The contact form's return address, `<form_origin>/<home_rel><slug_thanks>/` |
| `bookmark_key` | The `localStorage` key of the "Save page" button |

Page keys: every page sets `eyebrow`, `headline` and `lead`, and may set
`nav_<section>` to mark the current navigation item. The home page sets
`hero_cta1_*`, `hero_cta2_*`, `hero_link_*`, `spec_line`, `notice_*`,
`aud_*` and `aud1_*` to `aud4_*`, `met_*` and `met1_*` to `met4_*`, and
`briefing_cta_*`. The workspace sets `ws_*`, `about_heading` and its app
scripts; the playground `pg_*`, `about_heading` and its app scripts; the
notice page `countdown_value`, `countdown_label` and `body_heading`; the
contact page `contact_intro`, `contact_subjects` (raw `<option>` HTML),
`contact_placeholder`, `contact_privacy` (raw HTML) and `form_action`.
The sample pages set every key and are the reference. The workspace's
example values (`ws_ex1_value` to `ws_ex3_value`) are raw attribute
text: write a newline as `&#10;`, a double quote as `&quot;` and braces
as `&#123;` and `&#125;`, because the front matter parser reads `{x:` as
a mapping even inside a quoted string.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build
  re-bases them onto the theme's sub-path (`scripts/rebase_links.py`).
- **English only.**
- **Fixed navigation.** The header links to `/solutions/`, `/docs/`,
  `/innovation/`, `/news/`, `/about/` and `/workspace/`; a site keeps
  those pages.
