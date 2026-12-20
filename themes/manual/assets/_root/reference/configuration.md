# Configuration file

> Keys Sablo reads from sablo.toml in the project folder, with types, defaults and the release that added each.

Sablo 2.4 · Last updated 18 December 2026

## Example

```toml
store = ".sablo"
exclude = ["target/", "node_modules/", "*.log"]
compression = "zstd"

[keep]
last = 10
daily = 7
weekly = 4
monthly = 12
```

## Top-level keys

| Key | Type | Default | Since | Meaning |
|---|---|---|---|---|
| `store` | path | `".sablo"` | 1.0 | Where snapshots are kept, relative to the folder |
| `exclude` | list of patterns | `[]` | 2.2 | Paths left out of snapshots, in `.gitignore` syntax |
| `compression` | `"zstd"` or `"none"` | `"zstd"` | 2.0 | How chunks are compressed in the store |
| `chunk_size` | size | `"1MiB"` | 2.0 | Target chunk size; changing it stops sharing with older snapshots |

## The keep table

| Key | Type | Default | Since | Meaning |
|---|---|---|---|---|
| `last` | integer | `10` | 2.3 | Newest snapshots kept regardless of age |
| `daily` | integer | `7` | 2.3 | Days with one snapshot kept |
| `weekly` | integer | `4` | 2.3 | Weeks with one snapshot kept |
| `monthly` | integer | `12` | 2.3 | Months with one snapshot kept |

`SABLO_STORE` and `SABLO_CONFIG` override the file; see [environment](/reference/commands/).

## See also

- [How retention works](/concepts/retention/)
- [Exclude files](/guides/exclude-files/)
