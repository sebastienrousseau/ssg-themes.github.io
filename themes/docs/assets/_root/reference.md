# Front-matter keys

> Every key the layouts read and the markup that becomes a component, so a new page can be checked against one list.

## Keys on every page

The header, footer and page head read these, so every page defines them. `content/content.schema.toml` marks them required, and `ssg` names a missing one at build time.

| Key | What it controls |
| --- | --- |
| `title`, `description` | The page title and meta description |
| `name`, `version_label` | The brand beside the mark, and the version pill that links to the changelog |
| `locale_path`, `base_path` | Link roots for this language and for shared files |
| `nav_start` to `nav_changes`, with `slug_` keys | The five labels in the top navigation and where they point |
| `search_placeholder`, `label_search` and the other `find_` keys | The search field and every message its results panel prints |
| `label_copy`, `label_copied` | The copy button on code and its confirmation |
| `translation_key` | Pairs a page with its translations for `hreflang` |

## Documentation page keys

Pages using `layout: "doc"` add these.

| Key | What it controls |
| --- | --- |
| `crumb`, `crumb_parent`, `crumb_parent_href` | The breadcrumb trail and its `BreadcrumbList` data |
| `toc_1` to `toc_6`, with `_id` | The On this page list; a missing entry is left out |
| `cur_install` and the other `cur_` keys | Which side navigation link carries `aria-current` |
| `prev_href`, `next_href` and their labels | The named previous and next links |
| `md_url` | The Markdown copy behind Copy page and View as Markdown |
| `related_1_href` to `related_3_href`, with labels | Related pages, written by the build script |
| `faq_1_q` to `faq_4_a` | Question and answer pairs, also published as `FAQPage` data |
| `date`, `date_label`, `edit_href` | The Updated date and the Edit this page link |

## Home page keys

The home page uses `layout: "index"`.

| Key | What it controls |
| --- | --- |
| `headline`, `lead`, `hero_meta` | The hero heading, its one-sentence claim and the requirements line |
| `con_tab_1` to `con_tab_3`, `con_code_N`, `con_response` | The request console beside the hero |
| `t1_h` to `t6_h`, with `_kind` and `_body` | The six entry cards |
| `ask_h`, `ask_q`, `ask_a_N` | The Ask the docs band and its example answer |
| `task_1` to `task_4`, with `_href` | The Popular tasks links |

## Content classes

Plain HTML inside Markdown turns into the theme's components:

| Markup | Becomes |
| --- | --- |
| `div.tabs[data-tabs]` with `.tab-panel` children | Code tabs with one copy button |
| `div.callout.callout-note`, `callout-caution`, `callout-sample` | Note, caution and sample-content callouts |
| `section.endpoint` with `.endpoint-doc` and `.endpoint-code` | A two-column endpoint, parameters beside request and response |
| `span.method.method-get` and `put`, `post`, `delete` | An HTTP method badge |
| `dl.params` | A parameter list with types and required flags |
