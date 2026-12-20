# How snapshots work

> A snapshot is a list of files pointing at chunks of content, and identical chunks are stored only once.

Sablo 2.0 and later · Last updated 18 December 2026

## A snapshot is a list, not a copy

When you run `sablo snap`, Sablo walks the folder and splits each file into chunks of about 1 MB. Each chunk is named by the SHA-256 hash of its content. The snapshot itself is a small record listing every path, its permissions and the names of its chunks.

## Why repeat snapshots are cheap

A chunk whose name is already in the store is not written again. Change one line of a large file and only the chunk holding that line is new; every other chunk is shared with the earlier snapshot. That is why an unchanged folder produces no new snapshot at all, and why snapshotting every hour is practical.

## Where ids come from

A snapshot's id is the hash of its record. Two snapshots of identical content would have the same id, so the id also proves the content has not changed since. The six characters `sablo list` prints are the start of that hash, enough to tell snapshots apart in one project.

## What a snapshot does not hold

Snapshots record files, not processes. A database that is writing while you snapshot may be caught half-way through a write; stop it first or use its own export.

> **Tip**
>
> Because chunks are shared, deleting one snapshot frees only the chunks no other snapshot uses. [Retention](/concepts/retention/) is the safe way to do that.

## See also

- [How retention works](/concepts/retention/)
- [Exclude files](/guides/exclude-files/)
