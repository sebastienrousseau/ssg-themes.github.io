# Academic

A personal profile theme for one person's writing, research, talks and projects. Twelve editorial layouts share one shell with a hash-strict Content Security Policy, per-page JSON-LD graphs, a light and dark token system, a service worker, an on-site search runtime and an English and French language menu.

- **Demo:** <https://themes.static-site-generator.com/academic/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.67+
- **Tier:** site theme. Its layouts are the ones a live site builds from, so they carry no site's name, links or brand: every such value comes from page front matter (see [Branding a site](#branding-a-site)). A site that builds from this theme keeps its `_layouts/` byte-identical to the theme's.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP meta, `{{> header}}`, `{{#block "main"}}`, `{{> footer}}`, `{{#block "schema"}}`, `main.js` |
| `_layouts/header.html` | Primary navigation with submenus, language menu, colour-scheme control |
| `_layouts/footer.html` | Four-column footer, social links and the newsletter form, in a `newsletter` block the home layout empties (it carries its own call to action, and a page has one form) |
| `_layouts/styles.css` | The whole stylesheet. `partials/styles.html` links to it because `{{> styles}}` resolves `.html` names only |
| `_layouts/design-system.css` | Column system and fluid type scale, appended unlayered after the stylesheet |
| `_layouts/<layout>.html` | One file per layout, each `{{#extends "base"}}` and fills `main`, optionally `styles`, `schema` and `head_extra` |
| `_layouts/main.js`, `theme-init.js`, `search.js`, `search.css`, `sw.js` | Runtime |

| Layout | Used for | Sample page |
| --- | --- | --- |
| `index` | Home: hero with portrait, clock panel and credentials, body sections, closing call to action | `/` |
| `about` | Profile page | `/about/` |
| `articles` | Featured story and archive grid | `/articles/` |
| `report` | A dated article | `/2026-05-11-notes-on-writing-in-public/` |
| `papers` | Papers shelf and questions and answers | `/research/` |
| `project` | Project catalogue or product hub, with a `#catalog` anchor | `/projects/`, `/toolkit/` |
| `story` | Image-led page: docs, reference, recipes, case study | `/toolkit-docs/`, `/projects-featured/` |
| `playlist` | Playlist board | `/playlists/` |
| `contact` | Promise rail, form, other ways to reach the person | `/contact/` |
| `thank-you` | After a form is sent | `/thanks/` |
| `page`, `link` (and its `404` alias) | Prose pages and policies | `/editorial/`, `/privacy/`, `/404/` |

The sample person, Nora Valcourt, is fictional. English and French are complete and paired page for page by `translation_key`; the language menu offers those two editions only.

## Branding a site

The template engine sees only a page's own front matter (plus derived keys such as `url`), not `ssg.toml` or data files. So every site-wide value below is set in the front matter of every page that renders the layouts named. The engine does not HTML-escape `{{key}}`: write `&amp;` and `&lt;` yourself. Keys shown as `{{!key}}` in a layout are raw HTML.

Every page:

| Key | What it sets | Sample |
| --- | --- | --- |
| `brand_name` | Header wordmark, footer title, social link labels, article blog name | `Academic` |
| `brand_url` | `@id` base of the Person and WebSite nodes, breadcrumb home (with trailing slash) | `https://example.com/` |
| `brand_domain` | The domain the footer's carbon check looks up | `example.com` |
| `product_slug`, `product_name`, `product_short_name` | The product links in the header (`/<slug>/`, `/<slug>-docs/`, `/<slug>-reference/`, `/<slug>-recipes/`) and footer | `toolkit`, `Example Toolkit`, `Toolkit` |
| `icon_base` | Favicon at `<icon_base>/favicon.ico`, touch icon at `<icon_base>/v1/icons/<apple_touch_icon_sizes>.png`; empty uses the theme mark in `assets/marks/` | empty |
| `portrait_small`, `portrait_large` | Home sidebar portrait (320w and 640w candidates) and its preload; unset uses `image` alone | stock photo, 320 and 640 px |
| `seo_title` | The `<title>`; unset uses `title` | unset |
| `announce_text`, `announce_url`, `announce_badge` | Announcement bar above the header; unset hides it | the Example Toolkit guide |
| `rss_url` | Footer RSS link; unset uses `/rss.xml` | unset |
| `me_url_1` to `me_url_3` | `<link rel="me">` identities; empty skips | `https://example.com/nora` |
| `sample_query_1` to `sample_query_4` | `asi:sampleQuery` hints for search; empty skips | two topics |
| `print_footer` | Text in the bottom-left corner of printed pages; empty skips | `example.com` |
| `form_origin`, `csp_script_src`, `csp_frame_src`, `csp_connect_src`, `csp_img_src`, `csp_style_src`, `csp_font_src`, `csp_media_src` | Extra hosts for each CSP directive, after `'self'` (and `https://cloudcdn.pro` in `img-src` and `connect-src`) | `https://example.com`, `https://cdn.jsdelivr.net`, rest empty |
| `social_N_url`, `social_N_label`, `social_N_alt`, `social_N_icon` (N = 1 to 4) | Footer "Reach" links and the icon row; the icon is a file under `<cdn>/common/images/buttons/` | four example links |
| `newsletter_action`, `newsletter_label`, `newsletter_placeholder` | Footer newsletter form | `https://example.com/newsletter` |
| `footer_disclosure` | The disclosure sentence before the "Disclosure policy" link | `Personal site. Views are my own.` |
| `signatures_url` | The footer's "Verify signatures" link | `/trust/index.html` |
| `copyright` | Footer copyright line | `© 2026 Academic. Sample content under the MIT licence.` |
| `home_url`, `contact_url`, `hero_cta_url`, `hero_cta_label`, `nav_menu`, `footer_cols`, `footer_legal_links`, `footer_disclosure_link` | Optional. A second-language edition's home and contact links, and its own HTML for the primary menu, the footer columns and the legal links; unset, the built-in English menu and footer render | the French sample sets them |
| `ui_primary_nav`, `ui_colour_scheme`, `ui_theme_light`, `ui_theme_dark`, `ui_theme_system`, `ui_search`, `ui_get_in_touch`, `ui_toggle_nav`, `ui_newsletter`, `ui_subscribe`, `ui_social_links`, `ui_carbon`, `ui_carbon_title`, `ui_signatures`, `ui_signatures_title`, `ui_announcement`, `ui_rss`, `ui_breadcrumb`, `ui_home`, `ui_topics`, `ui_profile`, `ui_back_to_top`, `ui_ai_kicker` | Optional. Translated labels for the header and footer controls; unset, the English label renders | French labels on French pages |
| `schema_graph` | The site-wide JSON-LD graph (Person, WebSite, ...), raw. The generator's front-matter sniffer treats any literal `{` as non-YAML, so write it as a double-quoted YAML string with every `{` as `\u007b` and every `}` as `\u007d` | Person, WebSite, ProfilePage |

Pages using the `index` layout: `profile_name`, `author_location` (sidebar card), `hero_kicker`, `hero_credentials` (raw HTML), `hero_headline`, `hero_sub`, `hero_clock_caption`, `promo_banner`, `promo_banner_alt`, `promo_banner_title`, `promo_banner_sub`, `promo_secondary_url`, `promo_secondary_label`, and `ai_summary_query` (URL-encoded prompt for the "ask an AI assistant" links; empty hides that block).

Pages using `contact`: `form_action`, `contact_email`, `contact_message_placeholder`, `contact_kpi_N_value` and `contact_kpi_N_label` (N = 1 to 3), `contact_verified_url`, `contact_verified_label`, `contact_editorial_url`, `contact_editorial_label`, `brand_first_name`, `recaptcha` (a placeholder key skips the widget).

Pages using `articles`, `papers`, `playlist` or `project`: `collection_about`, the JSON-LD `about` text. Pages using `papers` or `project`: `faq_entities`, the JSON array of the FAQPage's questions (escaped as for `schema_graph`; empty leaves the FAQPage out). Pages using `playlist`: `playlist_collection`, the raw HTML of the board under the intro, and the optional `playlist_heading` and `playlist_jump_label` (unset, the hero reads "Playlists" and "Hear the latest playlist").

Pages using `project` may set their own rotating hero: `hero_title_lead`, `hero_title_word_1` to `hero_title_word_4`, `hero_title_label` (the heading's accessible name), `hero_contact_url`, `hero_contact_label` and `hero_catalog_label`. When `hero_title_lead` is unset the layout renders its built-in English hero, so a site that sets none of these keys gets the same page as before. Keep the lead and the four words under 70 characters together: the first word is repeated to close the loop, and search engines read every word as the heading.

Pages using `report` take the article furniture keys (`eyebrow`, `article_tags`, `author_*`, `published_iso`, `published_label`, `read_time`, `article_banner`, `report_rails`, `report_after`), and `report`, `papers`, `project`, `articles`, `contact`, `playlist` and `story` take the breadcrumb keys (`crumb_*`). Layout-specific keys added for the reference page designs (`hub_class`, `listing_eyebrow`, `page_no_hero`, the `contact_*` labels and others) are listed in [INTEGRATION.md](INTEGRATION.md), which also maps each key to the live site and lists what a site copies.

The required keys every page carries are declared in `content/content.schema.toml`: `title`, `description`, `layout`, `permalink`, `date`, `language`, `image`, `translation_key`.

## Build

```bash
ssg build -f themes/academic/ssg.toml
```

A site can also flatten the theme into twelve standalone layouts and compile those with the legacy `ssg -c -t -o` form; both routes render the same pages:

```bash
python3 themes/academic/tools/flatten.py themes/academic/_layouts /tmp/flat
```

`tools/extract_from_site.py` imports flat layouts back into this shape, so `extract` then `flatten` round-trips.

## Known limits

- **Root-only.** Links and asset paths are absolute (`/about/index.html`, `/main.js`) and the templates carry no `{{base_path}}`. The gallery build re-bases them onto `/academic/` after the fact (`scripts/rebase_links.py`, attribute values only, so inline-script hashes and `integrity` attributes stay valid). That pass does not reach the JavaScript: the search loader still addresses `/search-ui.json` at the host root, so a copy of the theme belongs at the root of its own host. The service worker precaches host-root paths, so `main.js` registers it only when it is itself served from the host root.
- **Built-in chrome is English.** Unset, the menu, footer columns and control labels render in English; the French sample pages set `nav_menu`, `footer_cols` and the `ui_*` labels.
- **Tag pages.** The theme ships no `tera/` templates, and `ssg.toml` sets `no_taxonomy_pages = true` (the generator's per-term listings are standalone pages outside the shell); the sample ships its own tags landing.
- **Manifest icon.** The sample's `icon` is a 192 px PNG; the generator declares the manifest icon as 512x512, so a site should point `icon` at a 512 px PNG.

## Security

Inline scripts are allowed by SHA-256 hash only. The generator extracts inline styles and scripts into `/_csp/` with Subresource Integrity and writes per-page script hashes into the edge header set (`_headers`), which also carries `frame-ancestors`. The layouts hold no hashes of their own, so a change to an inline block needs no manual update.

## Licence

MIT, as the rest of this repository, sample content included. The theme ships no font files: it uses Skeletonic's system font stack, so Apple devices render SF Pro and every other platform its own interface face.
