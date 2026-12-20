# Changelog

## 1.0.0 - Unreleased

- A theme for a single-purpose online generator tool: the working generator is the hero, above the fold, with one Generate action, Copy, a strength bar and the options beside it.
- Two modes, Passphrase (default) and Password, drawn in the browser with `crypto.getRandomValues` and rejection sampling. Earlier long-key, honeyword and terminal sections were removed; a 128-character password covers long keys.
- Sections for how it works (with the real API call and a dice method), privacy, preset uses and a native-disclosure FAQ.
- Strength shown as bits, picks and the number of possible results, with no crack-time estimates. The symbol set is counted as it is: 28 symbols, 90 characters in all.
- Every string `main.js` writes comes from the page, so the French edition reads French throughout, decimal comma included.
- No-JavaScript fallback that points to the dice method instead of showing a placeholder result.
- The full 7,776-word EFF list packed inside `main.js` as an arithmetic-coded string, checked byte for byte against `wordlist/eff_large_wordlist.txt` by `make check-wordlist`.
- Responsive layouts, light and dark modes and WCAG AAA colour tokens, in English and French. The visuals are the tool, a code panel and dice; no photographs.
- The layouts take the brand, badge, project links and footer text from front matter. Sample content is anonymous, uses the fictional Dicewright brand and is MIT licensed.
