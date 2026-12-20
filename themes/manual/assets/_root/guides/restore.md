# Restore files

> Find the snapshot that holds the version you want, then restore it in place or into a separate folder.

Sablo 2.0 and later · Last updated 18 December 2026

## Find the snapshot

List recent snapshots, or only those that changed a given path:

```bash
sablo list --limit 10
sablo list --path src/app.toml
```

## Restore one file or folder

Give the snapshot id and one or more paths, relative to the project folder:

```bash
sablo restore 7f3c2a src/app.toml
sablo restore 7f3c2a assets/
```

Sablo refuses to overwrite a file with unsaved changes unless you add `--force`.

## Restore into another folder

To compare before you overwrite anything, restore into a new folder instead:

```bash
sablo restore 7f3c2a --to ../restored
```

## Restore everything

```bash
sablo snap -m "before rollback"
sablo restore 7f3c2a --force
```

> **Danger**
>
> `--force` overwrites every changed file in the folder. Take a snapshot first, as above, so the rollback itself can be undone.

## See also

- [Command reference: restore](/reference/commands/)
- [How retention works](/concepts/retention/)
