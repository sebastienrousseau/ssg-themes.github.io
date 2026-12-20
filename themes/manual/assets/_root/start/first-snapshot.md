# Take your first snapshot

> Snapshot a practice folder, change a file, see what changed and put the old version back.

Sablo 2.4 and later · Last updated 18 December 2026

## Make a practice folder

```bash
mkdir -p ~/garden && cd ~/garden
printf 'tomatoes\nbeans\n' > plan.txt
```

## Start tracking it

`sablo init` creates a `.sablo` folder for the snapshots and a `sablo.toml` file for settings:

```bash
sablo init
```

## Take a snapshot

```bash
sablo snap -m "first plan"
```

Sablo prints the snapshot's short id, for example `a41f09`. Yours will differ: the id is computed from the folder's contents.

## Change something and snapshot again

```bash
printf 'tomatoes\nbeans\ncourgettes\n' > plan.txt
sablo snap -m "add courgettes"
sablo list
```

`sablo list` shows both snapshots, newest first, with their ids, times and messages.

## See what changed

Give `sablo diff` the id of the first snapshot. It compares that snapshot with the folder as it is now:

```bash
sablo diff a41f09
```

The output marks `courgettes` as an added line in `plan.txt`.

## Put the old version back

```bash
sablo restore a41f09 plan.txt
cat plan.txt
```

`plan.txt` holds the first plan again. The later snapshot is untouched, so you can restore the newer version the same way.

> **Tip**
>
> You have used the five commands most people need every day: `init`, `snap`, `list`, `diff` and `restore`. Delete `~/garden` when you are done; nothing else was changed.

## See also

- [Restore files](/guides/restore/)
- [How snapshots work](/concepts/snapshots/)
