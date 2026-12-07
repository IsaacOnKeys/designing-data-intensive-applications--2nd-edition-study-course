# Lab 01: Operational data vs. derived analytics

**DDIA 2e, chapter 1: Trade-offs in Data Systems Architecture | 15 minutes**

**Concepts:** OLTP/OLAP, source of truth, materialization, freshness

## Tasks

1. From the course root, run: python 01_architecture/starter.py. Predict the result before running.
2. Implement refresh_summary(db). In one transaction, replace the summary with customer totals from orders using DELETE and INSERT INTO ... SELECT ... GROUP BY. Rerun the starter to see the updated snapshot.
3. Run: python check.py 01. Stop when the checks pass.

## Expected observation

The initial snapshot is A=40, B=20. After inserting the new order, the source is A=45 but the snapshot remains A=40 until refreshed.

## Explain in one sentence

Why might you serve a slightly stale materialized summary instead of querying the operational database on every request?

If stuck, consult solution.py. Verify it with: python check.py 01 --solution.
