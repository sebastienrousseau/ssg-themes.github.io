# Changelog

## [1.0.0] - Unreleased

### Added

- Waveform: a site-tier theme for an animation library with live demos, from the production layouts of a live site, with five anonymous English sample pages (MIT).
- One shell (`base.html`) with header and footer partials that every layout extends, and the CSP, structured data and page scripts as partials.
- The gallery's three-state colour mode control (`theme-init.js`, `main.js`) and design-token vocabulary, with light, dark and Display P3 tokens gated at WCAG AAA (text 7:1, UI 3:1), and a menu button for the navigation below the wide breakpoint.
- Animation regions (`waves.js`): every canvas sits on its own opaque stage with its caption and a pause button below it; it draws one still frame for reduced motion and stops off screen.
- Every brand string (name, logo, icons, links, page scripts, image host, copyright holder) comes from front matter; the layouts name no site.
