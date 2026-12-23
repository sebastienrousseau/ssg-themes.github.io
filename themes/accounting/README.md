# Accounting

A website theme for a small accountancy practice, on the PRISM design: a
top bar with a Services panel, a home page (hero, a sample filing diary,
six service tiles, three onboarding steps, an about briefing and an FAQ),
service pages with their own FAQ and call to action, a services hub,
pricing, contact, accessibility, privacy and a 404, on light and dark
tokens gated at WCAG AAA. Type is the Skeletonic system stack, so no font
is downloaded.

- **Demo:** <https://themes.static-site-generator.com/accounting/>
- **Licence:** MIT, sample content included
- **Requires:** ssg 0.0.50+
- **Tier:** site theme. A live site builds from these layouts and keeps
  its own brand in its own front matter and content, never in the theme.

## Layouts

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, JSON-LD (`WebSite`, the practice as `AccountingService`, `WebPage`), `{{> header}}`, main region, `{{> footer}}`, scripts |
| `_layouts/header.html`, `footer.html` | Top bar with the Services panel; footer with link columns, the mode and motion controls and the copyright line |
| `_layouts/index.html` | The practice home page, with `FAQPage` JSON-LD when it has questions |
| `_layouts/page.html` | A content page with a review date, a "Save page" button, an optional FAQ and call to action, and `BreadcrumbList`, `Service` and `FAQPage` JSON-LD where the page sets their keys |
| `_layouts/404.html` | The not-found page |
| `_layouts/styles.css`, `main.js`, `theme-init.js` | The PRISM design's stylesheet and scripts |
| `_layouts/accounting-prism.css`, `accounting-prism.js` | The practice-site components layered on the PRISM design (filing diary, service tiles, contact list, tables, bookmarks) |

`content/` holds English sample pages for a fictional practice named
Accounting. Its address, telephone number (an Ofcom drama number),
prices and dates are sample data. The only image, the social card, loads
from cloudcdn.pro, which the CSP allows for `img-src`. Icons are beonux
glyphs, inlined.

## Branding a site

The layouts carry no names, domains or links of their own. The template
engine only sees a page's own front matter, so a site sets these keys on
every page:

| Key | Used for |
| --- | --- |
| `brand_name` | Header wordmark, feed titles, JSON-LD names |
| `site_origin` | JSON-LD `@id` and `url` prefix, without a trailing slash |
| `social_image`, `social_image_alt` | `og:image`, `twitter:image` and their alt text |
| `icon_url`, `touch_icon_url` | Optional SVG favicon and Apple touch icon; the theme mark is the default |
| `business_type` | The JSON-LD type of the practice, such as `AccountingService` |
| `business_description`, `business_email`, `business_phone`, `business_street`, `business_locality`, `business_country`, `business_area`, `business_hours`, `price_range` | The practice's JSON-LD node |
| `footer_status`, `copyright_year`, `copyright_url`, `copyright_holder`, `licence_note` | The footer status and copyright lines |
| `bookmark_key` | The `localStorage` key of the "Save page" button (pages using `page`) |

A content page (`layout: page`) may also set `service_name` and
`service_type` (a `Service` node), `faq_title` with `faq_q1`/`faq_a1` to
`faq_q5`/`faq_a5` (the question list and its `FAQPage` node; answers are
plain text), and `cta_title` with `cta_body` (the closing call to action;
`cta_url` and `cta_link` replace its default link to `/pricing/`).

The home page (`layout: index`) sets its copy: `hero_eyebrow`,
`hero_title`, `hero_title_muted`, `hero_lead`, `cta_label`, `hero_link`,
`spec_line`; `diary_eyebrow`, `diary_title`, `diary_title_muted`,
`diary_lead`, `diary_link`, `diary_caption` and `diary1_date`,
`diary1_when`, `diary1_what`, `diary1_note` (to `diary4_*`);
`svc_eyebrow`, `svc_title`, `svc1_eyebrow`, `svc1_title`, `svc1_body`,
`svc1_url`, `svc1_link` (to `svc6_*`) and `svc_cta`; `steps_eyebrow`,
`steps_title`, `steps_title_muted`, `steps_lead`, `step1_eyebrow`,
`step1_title`, `step1_body` (to `step3_*`) and `steps_cta`;
`about_link`; and the FAQ keys. `content/index.md` sets every key and is
the reference.

## Known limits

- **Root-only.** Links and assets are root-absolute. The gallery build
  re-bases them onto the theme's sub-path (`scripts/rebase_links.py`).
- **English only.**
- **Fixed navigation.** The header and footer link to `/services/`,
  `/bookkeeping/`, `/year-end-accounts/`, `/tax-returns/`, `/payroll/`,
  `/advisory/`, `/pricing/`, `/contact/`, `/accessibility/` and
  `/privacy/`; a site keeps those pages.
