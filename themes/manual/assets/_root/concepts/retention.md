# How retention works

> Retention keeps a recent run of snapshots plus one per day, week and month, and frees everything else.

Sablo 2.3 and later · Last updated 18 December 2026

## The rules

Retention is set in the `[keep]` table of [sablo.toml](/reference/configuration/). Each rule keeps the newest snapshot in each period, counting back from now:

| Rule | Keeps |
|---|---|
| `last = 10` | The ten newest snapshots, whatever their age |
| `daily = 7` | The newest snapshot of each of the last seven days |
| `weekly = 4` | The newest snapshot of each of the last four weeks |
| `monthly = 12` | The newest snapshot of each of the last twelve months |

A snapshot kept by any rule survives. `sablo prune` deletes the rest and then frees the chunks no surviving snapshot uses.

## Why the newest snapshot is always kept

If every rule were set to zero, pruning would delete the only record of the folder. Sablo treats the newest snapshot as kept regardless of the rules, so a mistaken setting can never empty the store.

## Seeing the effect first

`sablo prune --dry-run` prints which snapshots each rule keeps and which would go. Run it after changing the rules, before the scheduled job does it for you.

## See also

- [Configuration file: keep](/reference/configuration/)
- [Snapshot on a schedule](/guides/schedule/)
