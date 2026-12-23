# Desktop app and command line

> Read, search and ask your documentation offline, on macOS, Windows and Linux.

**Sample product:** The Docs desktop app and command line are fictional. This page shows how app documentation reads in this theme: platforms, install, shortcuts and troubleshooting.

## Platforms

| Platform | Minimum version | Architecture |
| --- | --- | --- |
| macOS | 14 Sonoma | Apple silicon and Intel |
| Windows | 11 | x64 and Arm64 |
| Linux | glibc 2.35 | x64 |

## Install the command line

**macOS**

```bash
brew install docs-cli
```

**Windows**

```powershell
winget install docs-cli
```

**Linux**

```bash
curl -fsSL https://example.com/docs-cli/install.sh | sh
```

## Read offline

The desktop app keeps a copy of your documentation on disk. It searches it with the same index as the website, so search and answers work on a train.

```bash
docs sync          # download the latest pages
docs ask "how do I rotate a key"
```

## Keyboard shortcuts

| Shortcut | Action |
| --- | --- |
| `⌘ K` or `Ctrl K` | Search or ask |
| `⌘ [` and `⌘ ]` | Back and forward |
| `⌘ Shift C` | Copy the page as Markdown |

## Troubleshooting

If `docs sync` reports `401`, someone revoked the stored key: run `docs login` to store a new one. If search finds nothing after an update, run `docs sync --reindex` to rebuild the local index.
