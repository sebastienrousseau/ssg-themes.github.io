# Changelog

## 1.0.0 - Unreleased

### Changed

- Type is the Skeletonic system stack (SF Pro on Apple devices, the platform UI face elsewhere) for text and display, and the system monospace for code; large display sizes track at about -0.022em. No font is downloaded.

- Redesigned as a calm product page: neutral grey ground, one deep-blue accent, a system font stack and the generated result set large in monospace as the hero object, inside a softly shadowed card with a sliding segmented control, the strength bar and Generate and Copy beneath it, and the options behind a hairline with switch-style toggles.
- Proportions from phi: spacing only from 1rem x phi^n, type steps from 1rem x sqrt(phi)^n, body line height 1.618, a 41.5rem measure, a 67.15rem wide column shared by header, content and footer, and 61.8/38.2 splits.
- Icons are beonux glyphs inlined (copy, completed, lock, user, key, code, chevron-down, menu); the theme mark sits in an accent app-icon tile.
- A theme for a single-purpose online generator tool: the working generator is the hero, above the fold, with one Generate action, Copy, a strength bar and the options beside it.
- Two modes, Passphrase (default) and Password, drawn in the browser with `crypto.getRandomValues` and rejection sampling. Earlier long-key, honeyword and terminal sections were removed; a 128-character password covers long keys.
- Sections for how it works (with the real API call and a dice method), privacy, preset uses and a native-disclosure FAQ.
- Strength shown as bits, picks and the number of possible results, with no crack-time estimates. The symbol set is counted as it is: 28 symbols, 90 characters in all.
- Every string `main.js` writes comes from the page, so the French edition reads French throughout, decimal comma included.
- No-JavaScript fallback that points to the dice method instead of showing a placeholder result.
- The full 7,776-word EFF list packed inside `main.js` as an arithmetic-coded string, checked byte for byte against `wordlist/eff_large_wordlist.txt` by `make check-wordlist`.
- Responsive layouts, light and dark modes and WCAG AAA colour tokens, in English and French. The visuals are the tool, a code panel and dice; no photographs.
- The layouts take the brand, badge, project links and footer text from front matter. Sample content is anonymous, uses the fictional Generator brand and is MIT licensed.
