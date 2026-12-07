# Lab 04: Index the query, not every column

**DDIA 2e, chapter 4: Storage and Retrieval | 15 minutes**

**Concepts:** B-tree indexes, composite indexes, query plans

## Tasks

1. From the course root, run: python 04_storage/starter.py. Predict the result before running.
2. Implement add_index(db) with a composite index on (tenant_id,ts), in that order. Rerun the starter to compare SCAN versus SEARCH. Query results must stay identical.
3. Run: python check.py 04. Stop when the checks pass.

## Expected observation

The plan changes from a table SCAN to an indexed SEARCH; both plans return the same 25 records.

## Explain in one sentence

Why does an index speed up this read workload but add storage and write overhead?

If stuck, consult solution.py. Verify it with: python check.py 04 --solution.
