# Ecommerce

Ecommerce is a storefront theme for small furniture and homeware shops,
built for Static Site Generator. It ships a home page, a collection with
category, material and price filters, six product pages, a demo basket, a
size guide, a materials and care guide, and delivery, returns, warranty and
contact pages, in English and French.

The sample shop, Larchwood, is fictional. Its pieces, prices, stock,
policies and reviews are invented to show the layout, and nothing is for
sale.

![Ecommerce screenshot](images/screenshot.png)

## What each page does

- **Collection** (`content/shop.md`): product cards in the page body. Category
  links use the address fragment (`shop/#lighting`); material and price are
  radio buttons. CSS does the filtering, so it works without JavaScript; the
  script only adds a live count and an empty state.
- **Product** (`content/shop/*.md`, layout `product`): photograph, a drawn
  dimension plate and finish swatches; price, options, quantity and the
  basket button; delivery, returns and warranty in one line each; a
  dimension table and the Markdown body for materials, care and any
  clearly labelled sample reviews.
- **Basket**: a `popover` drawer that opens without JavaScript and, with it,
  keeps lines in `localStorage`, one key per currency. It sends nothing and
  has no checkout; connect your own before taking orders.
- **Structured data**: product pages emit schema.org `Product` with an
  `Offer`, `OfferShippingDetails`, `MerchantReturnPolicy` and a
  `BreadcrumbList`, from front matter. There is no `aggregateRating`: do not
  add one unless the ratings are real and shown on the page.

## Build

From the repository root:

```sh
ssg build -f themes/ecommerce/ssg.toml
```

The committed `skeletonic.min.css` is the published Skeletonic Stylus v3.0.0
core. It loads before the hand-authored `styles.css`, so the theme's cascade
layers override the framework. Change `base_url`, the demonstration content
and the contact address before deployment.

## Accessibility and resilience

- WCAG 2.2 AAA colour-token targets in light and dark schemes
- 44-by-44-pixel controls and visible keyboard focus
- 320-pixel and 400% zoom reflow
- reduced-motion, forced-colour, print, no-JavaScript and no-CSS fallbacks
- same-origin content security policy and no third-party requests

Automated checks are evidence for the tested pages and environments, not a
permanent certification. Re-run the repository gates after changing content or
colours.

## Security

Every page carries one Content Security Policy, declared in
`_layouts/base.html` and identical across all themes in this suite:

```
default-src 'self'; base-uri 'none'; object-src 'none';
script-src 'self'; style-src 'self'; img-src 'self' data:;
font-src 'self'; connect-src 'self'; manifest-src 'self';
form-action 'self' {form_origin}
```

No inline script or inline style is permitted, so the generator extracts
both to external files covered by Subresource Integrity. Nothing loads from
a third-party origin.

The contact page's form posts to `form_action`, and `form_origin` is the
origin the policy allows it to post to. Both are set in the contact page's
front matter and default to placeholders on `https://example.com`. Point
`form_action` at your own form endpoint and `form_origin` at its origin
before you deploy, or the browser blocks the POST. The other pages carry
`form_origin` too; they have no form, so the directive is inert there.

## Licence

MIT.
