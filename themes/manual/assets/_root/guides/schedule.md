# Snapshot on a schedule

> Let the operating system run sablo snap for you, then let retention keep the store small.

Sablo 2.3 and later · Last updated 18 December 2026

Sablo has no background service of its own. Use the scheduler your system already has, and pass `-C` so the command runs in the right folder.

## Linux: a systemd user timer

Create `~/.config/systemd/user/sablo-garden.service`:

```ini
[Service]
Type=oneshot
ExecStart=%h/.local/bin/sablo -C %h/garden snap -m "scheduled" --quiet
```

and `~/.config/systemd/user/sablo-garden.timer`:

```ini
[Timer]
OnCalendar=hourly
Persistent=true

[Install]
WantedBy=timers.target
```

Then enable it:

```bash
systemctl --user enable --now sablo-garden.timer
```

## macOS and Windows

On macOS, a launchd agent with `StartInterval` set to `3600` runs the same command every hour. On Windows, create a Task Scheduler task that runs `sablo.exe -C %USERPROFILE%\garden snap --quiet` with an hourly trigger.

> **Tip**
>
> An unchanged folder produces no new snapshot, so an hourly schedule costs almost nothing on a quiet day. Add `sablo prune` to the same job to apply your [retention settings](/reference/configuration/).

## See also

- [How retention works](/concepts/retention/)
- [Command reference: snap](/reference/commands/)
