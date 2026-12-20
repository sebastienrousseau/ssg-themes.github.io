# Product

Product is a launch page theme for a physical product, built for Static
Site Generator and laid out the way hardware makers present a new device:
the product, its name and two actions first, then one claim per section.
The demonstration launches the Product Aero R1, a fictional road bike, in
English and French. The maker, models, prices, dates and specifications
are sample content.

![Product screenshot](images/screenshot.png)

## Pages

- **Overview**: a hero with the product drawing, tagline, Pre-order and
  Explore actions and a sample price; highlights where the drawing stays in
  place while captions scroll past and bring each part forward; a bento of
  specifications written as benefits; a finish picker; a night-road
  photograph; the three-model line-up; sustainability commitments; a
  closing call; footnotes that label the sample figures.
- **Tech specs** (`specs.md`): label and value rows written in Markdown,
  with a sizes and geometry table and an In the box list.
- **Compare** (`compare.md`): the three models side by side, as a Markdown
  table under drawings in each model's finish.
- **Pre-order** (`buy.md`): model, finish and size choices, contact
  fields, a total for the chosen model and a Questions? Answers. list.
- **Support** (`contact.md`) and **About this theme** (`about.md`).

## How the interactive parts degrade

- The finish picker and the buy page choices are radio buttons. CSS
  repaints the drawing with `:has()`; every swatch carries its name, so
  colour is never the only cue. With no script the picker still works.
- The highlights captions rise and fade with a CSS scroll-driven animation
  (transform and opacity only) where the browser supports it and the
  reader has not asked for reduced motion. A small script brings forward
  the part each caption describes; without it the whole drawing stays lit.
- The header is opaque by default and turns translucent only inside
  `@supports (backdrop-filter)`, and turns solid again under
  `prefers-reduced-transparency`.

## Replacing the product

The bike is one SVG symbol in `_layouts/partials/bike.html`, drawn once per
page and reused with `<use>`. Its parts are grouped as `bk-frame`,
`bk-cockpit`, `bk-wheels` and `bk-drive`, which the highlights steps name
in `data-part`. Replace the symbol with your own product drawing, or swap
the `<svg>` elements in the layouts for product photographs. Finish
colours are the `--fin-*` custom properties in `styles.css`.

## Build

From the repository root:

```sh
ssg build -f themes/product/ssg.toml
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
