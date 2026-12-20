# How search and answers work

> Search reads questions in plain words and ranks heading sections in the browser. Ask the docs answers by quoting those sections, each with its source.

## What search reads

Search covers every heading section of every page in the reader's language. The theme's build script splits each page at its `##` and `###` headings, so a result opens the section that answers the question, not only the page that holds it. The index is a static JSON file served with the site; no query leaves the browser.

## How results are ranked

Each section is scored with BM25, the ranking function most search engines start from, with matches in a page title or section heading counting more than matches in body text. Before scoring, the query goes through four steps:

1. **Words are reduced to stems**, so "authenticating", "authenticated" and "authentication" meet.
2. **Common words are dropped**, so "how do I" does not swamp the words that matter.
3. **Synonyms are added** from a short developer vocabulary, so a question about tokens also finds the page about keys, and one about setup finds the installation guide.
4. **Related words are added** from word vectors the build script learns from your own pages: words that keep appearing in the same sections end up close, and each word's nearest neighbours join the query at a lower weight.

A misspelt word that matches nothing is matched to the closest word in the index by shared letter triples, so a word typed with one letter missing or swapped still finds the page that spells it correctly.

## How Ask the docs answers

Type a question, or choose Ask the docs, and the panel composes an answer from the docs themselves. It takes the best-ranked sections, picks the sentences that share the most meaning with the question, and prints them with a numbered link to each source section.

**Note:** Answers are extracted, not generated. No language model runs and nothing is sent to a server, so an answer can only say what a page already says. When no section matches well enough, the panel says so and lists the closest pages instead.

## Agents and copy as Markdown

Every documentation page has Copy page and View as Markdown, which serve a plain Markdown copy of the page written by the same build script. The site root carries `llms.txt`, a short index of every page following the llms.txt proposal, and `llms-full.txt` with every page in reading order, so an assistant can read the whole documentation in one request.

## Keyboard

| Key | Action |
| --- | --- |
| `/` or `Ctrl K` (`⌘ K` on a Mac) | Focus the search field from anywhere |
| `↑` and `↓` | Move through results |
| `Enter` | Open the selected section |
| `Esc` | Close the results, then leave the field |

## Questions

### Does search send my query anywhere?

No. The index is a file on the same site, loaded the first time the search field is used, and matching runs in the browser.

### Does Ask the docs use a language model?

No. It selects and quotes sentences from the documentation and cites each one. It cannot invent a step that no page describes.

### How large is the index?

This demo's English index is about 65 KB, 21 KB compressed, and it loads only the first time the search field is used. The build script prints each index's size, so the cost stays visible as the documentation grows.

### Does it work without JavaScript?

The pages, navigation, contents list and code all work without scripts. Search and answers need JavaScript, so the search field is hidden when scripts are off.
