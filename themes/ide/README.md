# IDE: an SSG theme

IDE is a product site theme for an AI code editor or IDE, built for
Static Site Generator (SSG). Its demo presents Ondine, a fictional AI code
editor; every price, version, download and policy in the demo is sample
content.

![IDE screenshot](images/screenshot.png)

## What a page contains

- **Navigation** in the order developers evaluate an app: Product, Docs,
  Pricing, Changelog, with one Download action on the right.
- **Hero** with a short headline, two calls to action and an editor
  product shot drawn in HTML and CSS: file tree, an inline diff with
  accept and reject, an agent panel and a status bar. No image request.
- **Workflow bands** named for the jobs in order: Plan, Write, Review,
  Test, Ship, each backed by a small piece of real-looking output.
- **Models and privacy**, **integrations**, **pricing**, **download**
  (platforms, chips, requirements and copyable install commands), a
  **release band**, an **FAQ** and a closing call to action.
- **Docs** and **Changelog** pages (Keep a Changelog layout) with
  breadcrumbs and `BreadcrumbList` structured data.
- English and French editions, light and dark modes, and a translucent
  sticky header with an opaque fallback.

## Usage
Build the theme with SSG:
```sh
ssg build -f themes/ide/ssg.toml
```

Replace the `example.com` download, install and contact addresses with
your own before you publish.

## License
Dual-licensed under Apache 2.0 and MIT.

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

`form_origin` is set in each page's front matter and defaults to the
placeholder `https://example.com`. The theme has no form, so set it to your
own origin and the directive becomes inert.
