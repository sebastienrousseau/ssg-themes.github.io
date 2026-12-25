# Audio

Site theme for musicians: a DJ, a producer, a band or a small label. The home page opens on a dark stage with the act's name in heavy capitals, a photo and the latest release; then a band of tour cities, the release with a track-list player, the next live dates, the discography, a short biography, press and booking, and a newsletter sign-up. Inner pages cover the music, the tour, the biography, a press kit, booking, questions and the site's policies, in English and French, on light and dark tokens gated at WCAG AAA. The sample act, Audio, is fictional.

- **Demo:** <https://themes.static-site-generator.com/audio/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site can build from these layouts unchanged and keep its own brand in its own config and front matter.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD (`WebSite`, `MusicGroup`, the publisher and `WebPage`), header, main, footer, scripts |
| `_layouts/header.html` | The top bar: name, four links and a Booking button, the language selector, search and the colour-scheme control. Below 60em the links open as a sheet from a menu button; without JavaScript they show as a row under the name |
| `_layouts/footer.html` | Three link columns, the act's name in display type, the legal line and the credit |
| `_layouts/index.html` | The home hero (`eyebrow`, `headline`, `headline_role`, `lead`, `hero_alt`, `release_*`, `tour_cta`), then the page body |
| `_layouts/page.html`, `contact.html`, `404.html` | A stage hero with the page body; the booking form; the not-found page |
| `_layouts/styles.css`, `skeletonic.min.css` | Tokens and components; Skeletonic CSS |
| `_layouts/main.js`, `theme-init.js` | The menu, the colour-scheme control, the sample player and the language selector |

## Design

- **Type:** the Skeletonic system stack (SF Pro on Apple devices, each platform's own face elsewhere), no downloaded fonts. The stage look comes from weights of 800 to 900, capitals and tight tracking on display sizes.
- **Proportion:** golden ratio throughout: spacing 0.382 to 6.854rem in powers of phi, type in steps of the square root of phi, a 41.5rem measure, a 67.15rem wide column shared by the bar, the content and the footer, and 61.8/38.2 splits.
- **Colour:** the top bar, the heroes, the release band, the newsletter and the footer are a dark stage in both schemes, lit by a magenta to amber glow that never sits under text. The rest follows the light or dark scheme.
- **Motion:** headings rise in once and the band of cities slides with the scroll; both stop under reduced motion.

## Content blocks

The page bodies are Markdown with HTML blocks that use the theme's classes:

| Block | Markup |
| --- | --- |
| Release with player | `div.release` > `figure.release-art` + `div.release-body`, holding `div[data-player]` > `ol.tracks` > `li.track[data-length]` with `.track-title` and `.track-len` |
| Tour dates | `ol.dates` > `li.date` with `time.date-day`, `.date-where` (`.date-city`, `.date-venue`) and `.date-act` (`.status`, a ticket link); `li.date-past` for played dates |
| Discography | `ul.discs` > `li.disc` with an image, an `h3` link and a line of facts |
| Biography split | `div.split` > `figure.split-media` + `div.split-main`, with `dl.facts` |
| Press kit | `ul.kit` > `li` > `a[download]` with `b` and `span` |
| Cards | `div.cards` > `article.card` |
| Newsletter | `section.signup.stage` with `form.signup-form` |
| FAQ | the gallery's shared `section.faq` |

### The sample player

`main.js` turns each `[data-player]` list into preview buttons (`aria-pressed`), a deck with the title, a waveform and a clock, and announces the track politely. The theme ships no audio, so the previews are silent and the deck says so; the labels come from `data-label-play`, `data-label-pause`, `data-label-preview`, `data-label-idle` and `data-label-silent`. A real site connects its own `<audio>` files to the same buttons. Without JavaScript the track list stays a readable list.

## Branding a site with front matter

The template engine only sees a page's own front matter, so every page sets the site-wide keys (the samples show a complete set).

| Keys | Used for |
| --- | --- |
| `brand_name` | The act's name: top bar, footer, JSON-LD |
| `artist_genre`, `artist_description` | The `MusicGroup` node of the JSON-LD |
| `author_type, author_name, author_url, author_same_as` | The publisher node of the JSON-LD |
| `form_origin`, `form_action` | Origin added to the CSP `form-action`; the booking form endpoint |
| `cta_label` | The Booking button (default "Booking") |
| `nav_music`, `nav_tour`, `nav_about`, `nav_press`, `nav_contact` | Marks the current page in the top bar |
| `copyright_year, copyright_holder, copyright_url, licence_note` | Optional legal line; omitted when `copyright_holder` is unset |
| `footer_tagline` | The sentence in the footer |
| `logo_url` | An SVG logo in place of the theme mark, in the top bar and as the favicon |

## Translating the interface

Every interface string has an optional key with an English default, so an English site sets none of them and a translated page sets them all (the French samples do). `link_prefix` (default `{{site_path}}`) is the prefix of page links; a French page sets `/fr/`. The page slugs are keys too, so a translated site can use its own words: `slug_music`, `slug_tour`, `slug_about`, `slug_press`, `slug_faqs`, `slug_accessibility`, `slug_privacy`, `slug_terms` and `slug_made_with` default to the English slug with a trailing slash (`music/` and so on); the French samples set `musique/`, `tournee/`, `a-propos/`, `presse/`, `questions-frequentes/`, `accessibilite/`, `confidentialite/`, `conditions/` and `fait-avec-static-site-generator/`, and name the file to match.

| Key | English default |
| --- | --- |
| `label_skip`, `label_menu`, `label_nav` | Skip to main content, Menu, Primary |
| `label_music`, `label_tour`, `label_about`, `label_press` | Music, Tour, About, Press |
| `label_listen`, `label_artist`, `label_site` | Listen, Artist, Site |
| `label_contact`, `label_faqs` | Contact and booking, FAQ |
| `label_accessibility`, `label_privacy`, `label_terms`, `label_sitemap` | Accessibility, Privacy, Terms, Sitemap |
| `label_theme`, `label_theme_light`, `label_theme_dark`, `label_theme_system` | Theme, Light, Dark, System |
| `label_form_title`, `label_form_name`, `label_form_email`, `label_form_email_hint` | Send an enquiry, Your name, Email, Used only to reply to you. |
| `label_form_topic`, `label_topic_booking`, `label_topic_press`, `label_topic_other` | About, Booking a show or DJ set, Press and interviews, Something else |
| `label_form_event`, `label_form_message`, `label_form_send` | Date and city (optional), Message, Send enquiry |
| `label_home_page` | Back to the home page |
| `label_made_with`, `slug_made_with` | Made with Static Site Generator, `made-with-static-site-generator/` |

## Upgrading from the software theme

Before 2026-12-20 this theme presented an audio software product. The layouts and keys changed completely: the software pages (features, getting started, documentation, providers, signal views, changelog, contributing, security) are gone and redirect in the gallery to the nearest artist page, and the vendored wave library is no longer shipped. A live site on the old layouts must move its content to the new keys and blocks before it syncs.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build re-bases them onto `/audio/` (`scripts/rebase_links.py`).
- **Fixed asset paths.** `og:image` points at `images/screenshot.png` under the site root, which the gallery build rewrites to the suite's CDN, and the JSON-LD image and every photograph load from that CDN by full URL.
- **Generator-injected English.** The search panel the generator adds is English on every page.
- **Sample links.** Ticket, store and form links point at example.com.
