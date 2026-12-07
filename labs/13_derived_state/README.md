# Lab 13: Reconcile a materialized view

**DDIA 2e, chapter 13: A Philosophy of Streaming Systems | 20 minutes**

**Concepts:** Derived state, idempotent replay, end-to-end correctness

## Tasks

1. From the course root, run: python 13_derived_state/starter.py. Predict the result before running.
2. Implement rebuild(events), replaying each unique event ID once into customer totals. Reject conflicting payloads with the same ID. Implement differences(expected,observed), returning mismatched keys with (expected,observed) values, using zero for an absent key. Compare the reconstructed view with the corrupted view; the recovered state can replace the corrupted state.
3. Run: python check.py 13. Stop when the checks pass.

## Expected observation

Deduplicated replay yields A=13, B=20. The corrupted view differs for A, B and C.

## Explain in one sentence

Why retain the source log and independently reconcile derived data even when a pipeline is supposed to process events exactly once?

If stuck, consult solution.py. Verify it with: python check.py 13 --solution.
