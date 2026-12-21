# Investment

Investment is a private equity firm theme for Static Site Generator, in
English and French. Its home page follows the order a founder or an
investor reads a firm in: a hero with two routes (founders, investors) and an
investment criteria sheet, the firm in four figures, a four-step approach,
sectors, a portfolio grid of sample companies with one case study, the team,
insights, responsible investment and a closing contact section. The footer
carries a sample legal notice, and an Important information page shows where
a real firm states its regulatory status and risk warnings.

The sample firm, Investment, is fictional, and so are its companies,
people, figures and articles. Each is labelled as a sample, and nothing in
the theme is investment advice.

![Investment screenshot](images/screenshot.png)

## Build

From the repository root:

```sh
ssg build -f themes/investment/ssg.toml
```

The committed `skeletonic.min.css` is the published Skeletonic Stylus v3.0.0
core. It loads before the hand-authored `styles.css`, so the theme's cascade
layers override the framework. Change `base_url`, the demonstration content
and the contact address before deployment.

## Design

- Ivory paper, navy ink and brass rules (brass carries the actions in dark
  mode), with large headings and 17-pixel body text on a 1.618 line height
- golden-ratio proportions: spacing `--space-3xs` to `--space-xl` (0.382 to
  6.854rem, 1rem times powers of phi), type steps of the body size times
  powers of sqrt(phi), a 41.5rem reading measure, a 67.15rem wide width
  (measure times phi) shared by header, content and footer, and 61.8/38.2
  two-column splits
- a hero photograph of the Charging Bull (a local copy of the shared stock
  master), over a faint beonux Fold page ground drawn in CSS
- a header that is opaque by default and translucent only inside
  `@supports (backdrop-filter)`, with a `prefers-reduced-transparency`
  override
- cards that rise into view with a transform-only, scroll-linked animation,
  switched off by `prefers-reduced-motion`
- the theme mark (`assets/marks/`, inlined in the header and footer) is
  the logo hook: replace it with your own mark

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
