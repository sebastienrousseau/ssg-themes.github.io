# Install the Docs theme

> Copy the theme into your site, build its search index and run the generator. No package manager, bundler or server is involved.

## Requirements

The theme needs the `ssg` binary, version 0.0.56 or newer, and nothing else: no Node toolchain, no bundler and no package manager step. It is Markdown, HTML templates, one stylesheet and two small scripts.

```bash
ssg --version
```

## Add the theme

Copy the `docs` directory into your site's `themes/` directory:

**Linux and macOS**

```bash
cp -r themes/docs /path/to/your-site/themes/
```

**Windows**

```powershell
Copy-Item -Recurse themes\docs C:\path\to\your-site\themes\
```

The theme brings its own `ssg.toml`. Point it at your content and output with three keys:

| Key | What it does |
| --- | --- |
| `content_dir` | Where your Markdown lives |
| `template_dir` | The theme's `_layouts` directory |
| `output_dir` | Where the built site is written |

## Build the search index

Search and Ask the docs read a static index that the theme's own script builds from your Markdown. Run it whenever a page changes, then commit what it writes:

```bash
python3 themes/docs/tools/build_search.py
```

The script needs Python 3.11 or newer and its standard library only. It writes one index per language, a Markdown copy of every page, `llms.txt`, `llms-full.txt` and the related-pages links at the foot of each page.

## Build the site

Run the generator against the theme's configuration:

```bash
ssg build -f themes/docs/ssg.toml
```

**Note:** The output is a static site with no server code. Reading it needs no JavaScript; scripts add search, answers, code tabs, copy buttons and the colour-scheme control.

Continue to the [API quickstart](/docs/quickstart/) to see how a product's first request reads in this theme, or to [Configure the theme](/docs/configuration/) to set your own labels and languages.
