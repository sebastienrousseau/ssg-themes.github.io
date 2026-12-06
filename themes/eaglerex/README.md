# eaglerex.com

The production theme of <https://eaglerex.com>: the website of the Eagle Rex Cycling Club, ported from the site's Jekyll layouts. A home page with a full-height ride video behind the club crest and card links to the club's pages, a content page with a banner photograph, and a not-found page, on light and dark tokens gated at WCAG AAA.

- **Demo:** <https://themes.static-site-generator.com/eaglerex/>
- **Licence:** MIT
- **Requires:** ssg 0.0.50+ (the site builds with the latest release)
- **Tier:** site theme. This is the theme of one live site, carrying its chrome, origins and page budget.

## Where it comes from

`_layouts/` is the site's own layout set, kept identical to `eaglerex.github.io`:

| File | Role |
| --- | --- |
| `_layouts/base.html` | The shell: head, CSP, social tags, hreflang, JSON-LD (`SportsOrganization`, `WebSite`, `WebPage`, and `Article` on pages that set `article`), `{{> header}}`, main region, `{{> footer}}` |
| `_layouts/header.html`, `footer.html` | Corner controls (search slot, video pause, mode); footer with the copyright, policy links and the SSG credit |
| `_layouts/index.html`, `page.html`, `404.html` | The three page layouts |
| `_layouts/styles.css` | Tokens and components: the old Skeletonic look, restated as tokens |
| `_layouts/main.js`, `theme-init.js` | Mode control and the background video |

`content/` holds the site's seven pages and its 404 in English, the site's only language. `assets/_root/` holds the crest, the arrow, the icons, the banner photographs and the video, published at the root as on the site.

## The background video

The site's video was an 8.5 MB 1080p MP4 (with WebM and Ogg copies) that autoplayed on every visit. Here it is one 960x540 H.264 file of 604 KiB with no audio, and the home page first shows its poster, a 35 KB WebP:

- `main.js` sets the video source after the `load` event, and never when the visitor asks for reduced motion or the browser sends Save-Data.
- Once it plays, a 44px pause button appears beside the mode control (WCAG 2.2.2).
- It is dimmed to 34 percent brightness, so its brightest pixel is sRGB 87 and white text keeps at least 7:1 on every frame.

## Banner photographs

The three banners were 3000x1000 PNGs of 2.4 to 3.5 MB. They are WebP at 800 and 1600 pixels wide (7 to 50 KB), chosen by `srcset`.

## Known limits

- **Root-only.** Links and assets use `{{site_path}}`; the gallery build serves them under `/eaglerex/`.
- **English only**, as the live site is.
- **Search.** The generator adds its search button to the slot in the corner controls.
