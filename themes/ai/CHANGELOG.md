# Changelog

## [1.0.0] - Unreleased

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded.

### Added

- Assistant: documentation for an AI assistant product in many locales, with a landing page and terminal demo, docs pages, a section sidebar, version and language menus, and an offline search and ask dialog.
- Anonymous layouts: one shell with header, footer, sidebar and search partials replaces per-locale copies. The brand, icons, links, sidebar and every interface label are front matter, written into each page by `scripts/sync-chrome.py` from `chrome/chrome.toml`.
- Sample content for a generic assistant at example.com in English and French, MIT-licensed like the layouts.

### Accessibility

- Flat colours and an opaque header, AAA contrast in light and dark, and 44 px targets for every control and standalone link.
- The mode control names its state; menus are disclosure lists that close on Escape.
- Tabs and the terminal demo work without script: every panel shows and the demo is static text.
