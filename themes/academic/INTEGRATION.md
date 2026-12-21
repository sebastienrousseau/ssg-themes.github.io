# Adopting Academic on a live site

This theme is the site tier of a personal profile site. A live site adopts it by copying files and setting front-matter keys. It does not fork the layouts. Every person-specific value comes from page front matter. Every `{{#if}}` block has a fallback, so a key the site leaves unset renders the built-in English text, or renders nothing.

The steps below assume the site builds with ssg 0.0.67 or later (`{{#extends}}`, `{{#block}}` and `{{> partial}}`). An older build can use the flattened form; see [Flat layouts](#6-flat-layouts).

## 1. Copy list

Copy these paths over the site's own. Keep them byte-identical to the theme.

| From the theme | To the site | Notes |
| --- | --- | --- |
| `_layouts/*.html` | `_layouts/` | Shell (`base`, `header`, `footer`) and the twelve layouts |
| `_layouts/partials/` | `_layouts/partials/` | `crumbs.html`, `lang-switch.html`, plus the `styles.html` and `ds.html` symlinks (copy them as symlinks, `cp -P`) |
| `_layouts/styles.css`, `design-system.css`, `skeletonic.min.css`, `hubs.css` | `_layouts/` | Stylesheets. `styles.css` and `design-system.css` are inlined through the `partials/` symlinks and extracted to `/_csp/`; `skeletonic.min.css` and `hubs.css` are linked files. The generator fingerprints every one and adds Subresource Integrity. `hubs.css` holds the speaking, product-hub and trust rules, shared by the `articles` and `project` layouts so the browser caches one copy |
| `_layouts/main.js`, `theme-init.js`, `search.js`, `search.css`, `sw.js` | `_layouts/` | Runtime |
| `assets/_root/` | site root assets | `/_csp/web-vitals.js`, and `/api/clock/clock-{light,dark}.svg` for a static hero clock (skip these if the site serves a live `/api/clock`) |
| `assets/marks/` | optional | Only when `icon_base` is empty. A site with its own icons on cloudcdn.pro sets `icon_base` and skips this |
| `tools/flatten.py`, `tools/extract_from_site.py` | optional | For a flat-layout build, and to diff a site's flat layouts against the theme |

Do not copy `content/`, `ssg.toml`, `theme.toml` or `theme.json`: these hold the sample site.

## 2. What the site supplies

- **Content.** Page bodies, front matter, and the required keys in `content/content.schema.toml`: `title`, `description`, `layout`, `permalink`, `date`, `language`, `image`, `translation_key`.
- **Site-wide keys on every page.** The engine reads only a page's own front matter, so these must be on every page. A one-off script or the site's existing front-matter backfill can add them. See [Key map](#3-key-map).
- **Images on cloudcdn.pro.** Portrait, banners, cards and social buttons. The CSP allows `https://cloudcdn.pro` in `img-src`, `connect-src` and `media-src`.
- **Generated bodies.** The articles grid, product hubs and playlist board are page HTML that the site's generators already write. The layouts give these bodies the same classes the sample uses (`newsroom-card`, `proj-card`, `pl-*`).
- **Post-build furniture**, if the site keeps it: crumbs, article meta, rails, table of contents and pagination. See [Post-build compatibility](#5-post-build-compatibility).

## 3. Key map

The left column shows what the live site uses today. A blank cell means the value is hard-coded in the live layouts.

### Every page

| Live site | Theme key | Notes |
| --- | --- | --- |
| `seo_title` | `seo_title` | `<title>`. Unset falls back to `title` |
| `name`, `subtitle`, `image` | same | Home sidebar card. `profile_name` overrides the sidebar heading when `name` is the brand (the sample sets `name: Academic`). On every other layout `subtitle` is the opening paragraph under the h1: write it answer first, so the h1 and it stay within 50 words |
| `author_location` | same | Home sidebar location line |
| `portrait_small`, `portrait_large` | same | Sidebar portrait `srcset` (320w and 640w) and its preload. Unset means no `srcset` and no preload |
| `cdn` + `short_name` (favicon) | `icon_base` | Set `icon_base` to `{{cdn}}/{{short_name}}`. Empty uses the theme mark |
| `cdn` | `cdn` | Base for the social button images (`<cdn>/common/images/buttons/`) |
| hard-coded site name | `brand_name` | Header wordmark, footer, schema |
| hard-coded `https://…/` | `brand_url`, `brand_domain` | JSON-LD `@id` base, carbon check domain |
| hard-coded product links | `product_slug`, `product_name`, `product_short_name`, `product_tagline` | Header "Open source" menu, footer column |
| announcement line (from `sync_site_chrome.py`) | `announce_text`, `announce_url`, `announce_badge` | Unset hides the bar. The bar renders after `<main>`, at the top of the footer band, not above the header |
| primary menu (from `sync_site_chrome.py`) | `nav_menu` (raw HTML) | Unset renders the built-in English menu |
| footer columns (from `sync_site_chrome.py`) | `footer_cols` (raw HTML) | Unset renders the built-in English columns |
| social row (from `sync_site_chrome.py`) | `social_1_url` to `social_4_url`, with `_label`, `_alt`, `_icon` | Official button assets on the CDN |
| RSS link | `rss_url` | Unset uses `/rss.xml` |
| footer copyright, disclosure, legal | `copyright`, `footer_disclosure`, `footer_disclosure_link`, `footer_legal_links`, `signatures_url` | |
| newsletter form | `newsletter_action`, `newsletter_label`, `newsletter_placeholder`, `form_origin` | `form_origin` adds the host to `form-action` |
| site JSON-LD | `schema_graph` | Raw. Write `{` as `\u007b` and `}` as `\u007d` in a double-quoted YAML string |
| extra CSP hosts | `csp_script_src`, `csp_frame_src`, `csp_connect_src`, `csp_img_src`, `csp_style_src`, `csp_font_src`, `csp_media_src` | Appended after `'self'` |
| `rel="me"` links | `me_url_1` to `me_url_3` | |
| `asi:sampleQuery` | `sample_query_1` to `sample_query_4` | |
| printed-page footer | `print_footer` | |

### Second-language pages

The theme's built-in chrome is English. A French page sets its own:

- `home_url`, `contact_url`, `nav_menu`, `footer_cols`, `footer_legal_links`, `footer_disclosure_link`;
- the labels `ui_primary_nav`, `ui_colour_scheme`, `ui_theme_light`, `ui_theme_dark`, `ui_theme_system`, `ui_search`, `ui_get_in_touch`, `ui_toggle_nav`, `ui_newsletter`, `ui_subscribe`, `ui_social_links`, `ui_carbon`, `ui_carbon_title`, `ui_signatures`, `ui_signatures_title`, `ui_announcement`, `ui_rss`, `ui_breadcrumb`, `ui_home`, `ui_topics`, `ui_profile`, `ui_back_to_top` and `ui_ai_kicker`.

The French sample pages under `content/fr/` set all of these, so they can be copied as a starting point.

### Home (`index`)

`hero_kicker`, `hero_headline`, `hero_sub`, `hero_credentials` (raw), `hero_cta_url`, `hero_cta_label`, `hero_clock_caption`, `promo_banner`, `promo_banner_alt`, `promo_banner_width`, `promo_banner_height`, `promo_banner_title`, `promo_banner_sub`, `promo_secondary_url`, `promo_secondary_label`, `ai_summary_query` (URL-encoded; empty hides the AI links).

The body sections are page HTML. The sample home shows every class: `read-as`, `feat-card` with `#paper` (its visual holds an empty `<span class="feat-card-current" aria-hidden="true"></span>` after the photo, which draws the decorative current), `offer` with `offer-artefact`, `proof-rail`, `brands`, `proof-credibility`, `newsroom-grid feat-latest-grid` (the carousel attaches to `#latest`), and `newsletter-band`. The live home generator (`regen_homepage.py`) can keep writing them.

### Articles (`report`)

| Live post-build furniture | Theme key |
| --- | --- |
| breadcrumbs | `crumb_section_label`, `crumb_section_url`, `crumb_parent_label`, `crumb_parent_url`, `crumb_label`, `crumb_url` |
| eyebrow | `eyebrow` |
| deck | `subtitle` (gets the `deck` class when `author_name` is set) |
| topic tags | `article_tags` (raw HTML links) |
| byline and dates | `author_name`, `author_url`, `author_image`, `author_image_alt`, `published_iso`, `published_label`, `read_time` |
| banner figure | `article_banner` (any value turns it on), with `banner`, `banner_alt`, `banner_width`, `banner_height` |
| action and share rails, table of contents | `report_rails` (raw, before the article) |
| post-lead, byline strap, pagination | `report_after` (raw, after the article) |

### Other layouts

- `contact`: `form_action`, `contact_email`, `contact_message_placeholder`, `contact_kpi_N_value` and `contact_kpi_N_label` (N = 1 to 3), `contact_verified_url`, `contact_verified_label`, `contact_editorial_url`, `contact_editorial_label`, `brand_first_name`, `recaptcha`. For another language: `contact_legend`, `contact_label_name`, `contact_label_email`, `contact_label_subject`, `contact_label_message`, `contact_submit`, `contact_aside_title`, `contact_aside_label`, `contact_promise_label`, `contact_eyebrow_direct`, `contact_eyebrow_verified`, `contact_eyebrow_editorial`, `contact_aside_note` (raw), `contact_subject_options` (raw `<option>` list) and `eyebrow`.
- `articles`: `listing_eyebrow` and `listing_meta` (raw) switch the hero to the reference listing header (eyebrow, `name` as the heading, meta line). The filters and cards are page HTML.
- `articles`, `papers`, `playlist` and `project`: `collection_about`. `papers` and `project` also take `faq_entities`.
- `playlist`: `playlist_collection` (raw), `playlist_heading`, `playlist_jump_label`.
- `project`: `hub_class` renders the page as a product hub (crumbs, then `div.<hub_class>` around the content, no standard hero). The toolkit sample uses `speaking-page iso20022-mcp-page product-hub-page`, and trust uses `trust-page`. Without it, the rotating hero takes `hero_title_lead`, `hero_title_word_1` to `hero_title_word_4`, `hero_title_label`, `hero_contact_url`, `hero_contact_label` and `hero_catalog_label`.
- `page`: `page_no_hero` (the content carries the heading), `page_bare` (no `.wrap`), `page_speaking` and `page_cs_hub` (page-scoped styles for the speaking and case-study hubs), and `tag_toggle_show` / `tag_toggle_hide` (tag-list toggle labels).
- Crumbs, through `partials/crumbs.html`: `report`, `papers`, `project`, `articles`, `contact`, `playlist`, `story` and `page`.

### Behaviour in `main.js`

- **Read-as lens.** It runs on any page with a `.read-as` control and `section[data-audience]` blocks inside `.home-content` or `.product-hub-page`. The audiences are the buttons' `data-read` values, so a page names its own. Per-audience copy comes from attributes on `.read-as`: `data-summary-<aud>` (summary line), `data-sub-<aud>` (hero line and meta description) and `data-title-<aud>` (document title, after the brand). `details.mcp-lens-details` can list the lenses that fold it in `data-closed-for`. The reference site hard-coded boards, engineers and regulators with their copy. To keep that behaviour, move the copy into these attributes and add `data-closed-for="boards regulators"` to its lens details.
- **Current section.** If the header has no `aria-current` link, the script marks the page's own menu link `aria-current="page"` and its top-level section `aria-current="true"`. It matches the page path and the breadcrumb trail. A build that already marks the menu, as the reference site's post-build does, is left alone.

## 4. Page structure

Every layout renders one `<main id="main">` that holds the page's h1 and its opening paragraph first, then the body:

```html
<main id="main" class="ap-page">
  <section class="ap-hero"><h1>…</h1><p class="sub">subtitle</p></section>
  <div class="content ap-section"><div class="wrap">…page body…</div></div>
</main>
```

The home page keeps its own `main.prose`. The rules that used to read `main.content` now read `.content:is(main,div)`, with the same specificity, so they style the body wrapper the same way. Rules for `main p`, `main a`, `main li` and the column-width cap skip the hero (`:not(:where(.ap-page > :not(.content)) *)`), so the hero looks as it did outside `<main>`.

- A post-build script that looks for `<main id="main" class="content` must look for `<div class="content ap-section">` (or `main > .content`) instead. `main.js` finds both.
- Crumbs stay before `<main>`, except on `story` and `playlist`, where they sit between the hero and the body.
- The hero fade-in and the `[data-reveal]` scroll reveal run only under `@media (scripting: enabled)`. With JavaScript off, the h1, its paragraph and every revealed block show at once.
- Paragraphs of body copy in `<main>` are at least 16px with a 1.5 line height: `--fs-small` resolves to `1rem` inside a paragraph, and the lead size never drops below 20px.

## 5. Post-build compatibility

Every piece of article furniture sits behind an `{{#if}}`. A site whose post-build step still injects crumbs, meta, rails and pagination leaves those keys unset and gets the same page it gets today, with nothing duplicated. To move a piece into the layout, set its key and remove that step from the post-build script, one piece at a time.

`scripts/generators/sync_site_chrome.py` rewrites the menu, announcement and footer regions inside each flat layout. With the theme, those regions live once, in `header.html` and `footer.html`, behind `nav_menu`, `announce_*` and `footer_cols`. Pick one of these:

1. **Recommended.** Have the script write those keys into front matter instead of rewriting layouts, and point its `--check` test at the keys.
2. Leave the keys unset and edit the built-in menu in `header.html`. This forks the theme, which this guide avoids.

## 6. Flat layouts

```bash
python3 themes/academic/tools/flatten.py themes/academic/_layouts /tmp/flat
```

This writes twelve standalone layouts with the header, footer and partials inlined. Use it to compare against a site's current flat `_layouts/` (`diff -r`), or to build with a version of ssg that predates `{{#extends}}`. `tools/extract_from_site.py` reverses it.

## 7. Checklist

- [ ] Copy the files in [Copy list](#1-copy-list). `diff -r` against the theme shows no changes.
- [ ] Every page carries the site-wide keys. `grep -L brand_name` over the content returns nothing.
- [ ] French pages set `nav_menu`, `footer_cols` and the `ui_*` labels.
- [ ] `icon_base`, `cdn` and every image point at cloudcdn.pro.
- [ ] `schema_graph` parses as JSON once `\u007b` and `\u007d` are decoded.
- [ ] The post-build furniture is either injected or set by keys, never both. Each article has exactly one `nav.crumbs` and one `.article-meta`.
- [ ] Every page has one `<main>` holding one `<h1>`, and the first paragraph after the h1 says what the page is. No post-build step inserts a block (announcement, sidebar, table of contents) before them. `scripts/readability.py` and `tests/aaa/content-first.mjs` in the theme gallery check both.
- [ ] Post-build hooks that targeted `main.content` target `main > .content`.
- [ ] `sync_site_chrome.py` writes keys, or is retired.
- [ ] The build output contains no literal `{{`: `grep -rl '{{' public/` is empty.
- [ ] CSP: the browser console shows no violations, and `form_origin` and `csp_*` list only the hosts in use.
- [ ] Contrast, links, schema and Lighthouse checks pass as they did before the switch.

## Differences from the reference site

The theme follows the gallery's rules. Where the reference site differs, the theme keeps the rule, and a site that adopts the theme gets the rule's behaviour:

- **Fonts.** The Skeletonic system stack (`-apple-system, system-ui, "SF Pro Text", …`) and its monospace stack, with no web fonts.
- **Icons.** Beonux glyphs: carousel chevrons, offer icons, the RSS link and the back-to-top button. Brand social buttons use the official assets on the CDN.
- **Language menu.** One shared English and French switch, instead of a flag grid.
- **Brand.** The theme mark and the brand name in the header.
- **Third parties.** No third-party form host or player is built in. The form and CSP hosts come from keys.
- **Content first.** The h1 and its opening paragraph are inside `<main>` and come before any secondary block; the announcement bar follows `<main>`; no copy waits for JavaScript to appear.
- **Accessibility gates.** Every tap target is at least 44px, including breadcrumbs, contents rows and tags. The dark submenu text meets 7:1, and the home intro is a labelled `<section>`, so the page has only one banner landmark.
- **Text over photos.** Where axe could not measure copy on a photo, the copy has its own solid ground. The `#paper` eyebrow and title share one solid black panel over the photo's upper left. The case-study hub's hero copy sits on a solid black panel over the photo from 900px, and below the photo under 900px; the hub hero has no darkening layer. The latest carousel's cards carry the page's own ground.
- **Photo crops.** The mobile cards in the latest carousel use 4:3 instead of the reference's portrait 140:193. No photo loses more than 30% of its frame.
