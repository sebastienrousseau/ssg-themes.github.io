# Exclude files from snapshots

> Add patterns to the exclude list in sablo.toml, then preview a snapshot to confirm what is left out.

Sablo 2.2 and later · Last updated 18 December 2026

## Add the patterns

Open `sablo.toml` in the project folder and list what to leave out. A pattern ending in `/` matches a folder and everything in it:

```toml
exclude = ["target/", "node_modules/", "*.log", ".env"]
```

Patterns follow the same rules as `.gitignore`. Sablo also reads a `.sabloignore` file if you prefer to keep them out of the settings.

## Preview before you snapshot

`--dry-run` lists what would be stored without writing anything:

```bash
sablo snap --dry-run
```

Check that the excluded folders are absent from the list, then take the snapshot for real.

> **Warning**
>
> Excluding a file does not remove it from snapshots you already took. To drop it from those too, run `sablo prune --path .env` after you change the list.

## See also

- [Configuration file: exclude](/reference/configuration/)
- [How snapshots work](/concepts/snapshots/)
