# How search and answers work

> Search reads questions in plain words and ranks heading sections in the browser. Ask the docs answers by quoting those sections, each with its source.

## What search reads

Search covers every heading section of every page in the reader's language.
The theme's build script splits each page at its `##` and `###` headings. A
result then opens the section that answers the question, not just the page
that holds it. The index is a static JSON file served with the site, and no
query leaves the browser.

## How results are ranked

Search scores each section with BM25, the ranking method most search
engines start from. A match in a page title or a section heading counts for
more than one in body text. Before scoring, the query goes through four
steps:

1. **Stems:** search cuts words down to their stem, so "authenticating",
   "authenticated" and "authentication" meet.
2. **Common words:** it drops words like "how do I", so they do not drown
   out the words that matter.
3. **Synonyms:** it adds words from a short developer vocabulary. A
   question about tokens also finds the page about keys, and one about setup
   finds the install guide.
4. **Related words:** the build script learns word vectors from your own
   pages. Words that often share a section end up close together. Each
   word's nearest neighbours join the query, at a lower weight.

A misspelt word may match nothing. Search then picks the closest word in
the index by the letter triples they share. A word with one letter missing
or swapped still finds the page that spells it right.

## How Ask the docs answers

Type a question, or choose Ask the docs, and the panel builds an answer from
the docs themselves. It takes the best sections and picks the sentences
closest in meaning to the question. It prints them with a numbered link to
each source section.

**Note:** The panel quotes answers; it does not write them. No language model runs and nothing goes to a server, so an answer can only say what a page already says. When no section matches well enough, the panel says so and lists the closest pages instead.

## Agents and copy as Markdown

Every documentation page has Copy page and View as Markdown. Both serve a
plain Markdown copy of the page, written by the same build script.

The site
root holds `llms.txt`, a short index of every page that follows the
llms.txt proposal. It also holds `llms-full.txt`, with every page in reading
order. An assistant can read the whole documentation in one request.

## Keyboard

| Key | Action |
| --- | --- |
| `/` or `Ctrl K` (`⌘ K` on a Mac) | Focus the search field from anywhere |
| `↑` and `↓` | Move through results |
| `Enter` | Open the selected section |
| `Esc` | Close the results, then leave the field |

## Questions

### Does search send my query anywhere?

No. The index is a file on the same site. The browser loads it the first time you use the search field and runs the matching itself.

### Does Ask the docs use a language model?

No. It selects and quotes sentences from the documentation and cites each one. It cannot invent a step that no page describes.

### How large is the index?

This demo's English index is about 65 KB, or 21 KB compressed. It loads only the first time you use the search field. The build script prints each index's size, so you see the cost as the documentation grows.

### Does it work without JavaScript?

The pages, navigation, contents list and code all work without scripts. Search and answers need JavaScript, so the theme hides the search field when scripts are off.
