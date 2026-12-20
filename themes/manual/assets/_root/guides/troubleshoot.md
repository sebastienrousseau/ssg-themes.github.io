# Fix common errors

> Find the message you saw, run the fix, then run the command again.

Sablo 2.4 · Last updated 18 December 2026

## command not found: sablo

The folder holding `sablo` is not on your `PATH`. With the install script that folder is `~/.local/bin`:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.profile
```

Open a new terminal and run `sablo --version` again.

## error: store is locked (exit code 3)

Another `sablo` process is writing to the same store, often a scheduled job. Wait for it to finish. If no other process is running, the lock was left by a crash; remove it with:

```bash
sablo check --unlock
```

## error: permission denied

Sablo could not read a file in the folder. Either fix the file's permissions or [exclude it](/guides/exclude-files/). Sablo never runs with more rights than your user.

## error: check failed (exit code 4)

`sablo check` found a damaged chunk in the store, usually after a disk fault. Run `sablo check --repair`; it rebuilds what it can from the remaining copies and lists any snapshot it could not save.

> **Tip**
>
> Add `--verbose` to any command to see each step it takes. Paste that output when you [report a problem](https://example.com/issues/).

## See also

- [Exit codes](/reference/commands/)
- [Install Sablo](/start/install/)
