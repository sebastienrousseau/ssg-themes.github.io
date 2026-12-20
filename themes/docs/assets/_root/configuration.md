# Configure the theme

> Labels, languages, colour and proportions are each set in one place, so a change never means editing a template.

## Front matter

No layout holds a hard-coded sentence. Navigation labels, button text, breadcrumb names and search prompts are all front-matter keys. So is the word "Copy" on code blocks. Translating the theme never means editing HTML.

```yaml
nav_start: "Get started"
label_toc: "On this page"
search_placeholder: "Search or ask a question"
```

**Caution:** `content/content.schema.toml` marks each key every page needs as required, and `ssg` names it if it is missing. Any other key a page leaves out renders empty; it does not fall back to English. Check new pages against the [front-matter reference](/docs/reference/).

## Side navigation

The side navigation follows the Diataxis split: Get started, Guides, Concepts, then the reference areas for the API, the SDKs and libraries, and the apps. Each link has a `cur_` key. The page it names sets that key to ` aria-current="page"`. That highlights the link and tells screen readers where they are.

## Adding a language

Declare the locale in `ssg.toml`:

```toml
[i18n]
default_locale = "en"
locales = ["en", "fr", "de"]
url_prefix = "sub_path"
```

Then add `content/de/` with one file per page. Pages that share a `translation_key` are translations of each other; the build uses that key to write the `hreflang` links. Search builds one index per language, so a German reader searches German pages.

## Colour tokens

The theme declares each colour once, as a custom property, and uses it nowhere else:

```css
--ink: #1d1d1f;      /* body text       */
--ink-soft: #3a3a3c; /* secondary text  */
--accent: #4a2fbd;   /* links, buttons  */
--surface: #f5f5f7;  /* tiles and code  */
```

CI checks every pair, so a token that fails contrast fails the build. See [Accessibility](/docs/accessibility/) for the thresholds.

## Proportions

Spacing, type and widths all derive from the golden ratio, 1.618.

Spacing steps are 0.382, 0.618, 1, 1.618, 2.618, 4.236 and 6.854 rem. Type steps multiply by the square root of 1.618. The page width is the reading measure times 1.618. Change `--measure` and the rest of the layout follows.
