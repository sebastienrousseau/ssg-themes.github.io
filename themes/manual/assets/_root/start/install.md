# Install Sablo

> Install the sablo command, put it on your path and check that it reports version 2.4.

Sablo 2.4 and later · Last updated 18 December 2026

## Check the requirements

Sablo runs on 64-bit systems only:

| System | Minimum version | Processors |
|---|---|---|
| Linux | glibc 2.31 or musl | x86-64, ARM64 |
| macOS | 13 Ventura | Apple silicon, Intel |
| Windows | 10 | x86-64, ARM64 |

It needs about 15 MB of disk for the program, plus room for your snapshots.

## Run the install script (Linux and macOS)

The script downloads the release for your system, checks its SHA-256 sum and copies `sablo` to `~/.local/bin`:

```bash
curl -fsSL https://example.com/install.sh | sh
```

> **Warning**
>
> Read a script before you pipe it to a shell. Download it with `curl -fsSL https://example.com/install.sh -o install.sh`, open it, then run `sh install.sh`.

## Install from an archive (any system)

Download the archive for your system from the [release page](https://example.com/releases/), unpack it and move the `sablo` binary to a folder on your `PATH`. On Windows, unpack `sablo.exe` to `%LOCALAPPDATA%\Programs\sablo` and add that folder to your user `Path`.

## Check that it works

Open a new terminal so it picks up the new `PATH`, then run:

```bash
sablo --version
```

You should see:

```text
sablo 2.4.0
```

If the shell says the command is not found, the folder holding `sablo` is not on your `PATH`; the [troubleshooting guide](/guides/troubleshoot/) shows how to fix it.

## See also

- [Your first snapshot](/start/first-snapshot/)
- [Fix common errors](/guides/troubleshoot/)
