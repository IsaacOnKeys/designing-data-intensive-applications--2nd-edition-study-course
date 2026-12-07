# Lab 06: Read your own writes

**DDIA 2e, chapter 6: Replication | 20 minutes**

**Concepts:** Asynchronous replication, stale reads, session guarantees

## Tasks

1. From the course root, run: python 06_replication/starter.py. Predict the result before running.
2. In the single-leader simulation, implement session_read(key,min_version). Read the follower if its version is sufficient; otherwise read the leader. Return (value,version,replica_name). Raise ValueError if the leader is also too old. This is a per-key guarantee, not a full distributed database.
3. Run: python check.py 06. Stop when the checks pass.

## Expected observation

Immediately after the write, the follower returns old. A session read requiring the new version routes to the leader; after catch-up it routes to the follower.

## Explain in one sentence

Why does read-your-writes consistency not imply that all clients immediately observe all writes?

If stuck, consult solution.py. Verify it with: python check.py 06 --solution.
