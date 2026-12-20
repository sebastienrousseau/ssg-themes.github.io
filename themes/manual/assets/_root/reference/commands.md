# Commands

> Synopsis, flags and behaviour of each sablo subcommand, then the global options, exit codes and environment.

Sablo 2.4 · Last updated 18 December 2026

## Synopsis

```text
sablo [-C DIR] [--config FILE] [--quiet | --verbose] COMMAND [ARGS]
```

## Commands

| Command | Does | Main flags |
|---|---|---|
| `init` | Creates `.sablo` and `sablo.toml` in the folder | `--store PATH` |
| `snap` | Takes a snapshot if anything changed | `-m TEXT`, `--dry-run` |
| `list` | Lists snapshots, newest first | `--limit N`, `--path PATH`, `--json` |
| `show ID` | Prints one snapshot's record | `--json` |
| `diff ID [ID2]` | Compares a snapshot with the folder or another snapshot | `--stat` |
| `restore ID [PATH]` | Restores files from a snapshot | `--to DIR`, `--force` |
| `prune` | Applies the retention rules | `--dry-run`, `--path PATH` |
| `check` | Verifies every chunk in the store | `--repair`, `--unlock` |

## Global options

| Option | Meaning |
|---|---|
| `-C DIR` | Run as if started in `DIR` |
| `--config FILE` | Read settings from `FILE` instead of `sablo.toml` |
| `--quiet` | Print errors only |
| `--verbose` | Print each step |
| `--version` | Print the version and exit |

## Exit codes

| Code | Meaning |
|---|---|
| 0 | Success, including a `snap` with nothing to store |
| 1 | An error; the message says which |
| 2 | Wrong arguments |
| 3 | The store is locked by another process |
| 4 | `check` found damage it could not repair |

## Environment

| Variable | Effect |
|---|---|
| `SABLO_STORE` | Overrides `store` from the configuration |
| `SABLO_CONFIG` | Path of the configuration file |
| `NO_COLOR` | Turns off coloured output when set to any value |

## See also

- [Configuration file](/reference/configuration/)
- [Fix common errors](/guides/troubleshoot/)
