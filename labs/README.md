# DDIA second edition — micro-labs

One independent, hands-on exercise for every chapter of the accompanying video course.
The goal is to understand central engineering trade-offs, not cover every subchapter
or learn a new tool from scratch.

## Setup (once)

- Python 3.10+ with the standard library (including sqlite3). No pip installs, Docker,
  cloud accounts, database servers, or network connection.
- Extract the archive, open DDIA_Micro_Labs in VS Code, then open its terminal.
- Run: python --version
- Run: python check.py 01 --solution
- On Windows, use py instead of python if your installation requires it.

## Workflow

1. After the chapter's core lectures, open the corresponding lab README.
2. Run its supplied baseline. Edit only the TODO functions in starter.py.
3. From the course root run: python check.py 01 (substitute the current chapter number).
4. When the checks pass, answer the one-sentence concept question and move on.
5. If stuck, consult solution.py. Test it with: python check.py 01 --solution

Compare your answer with CONCEPT_ANSWERS.md if you want feedback.
No written report, extra deployment, or setup is required. All datasets are synthetic.
SQLite genuinely executes SQL, indexes and transactions. Replication, partitioning,
faults, quorum behavior, batch workers and streaming here are deliberately small
deterministic simulations. Tests check the exercise, not production readiness.

## Sequence

| Ch. | Lab | Concepts | Minutes |
|---|---|---|---:|
| 01 | [Operational data vs. derived analytics](01_architecture/README.md) | OLTP/OLAP, source of truth, materialization, freshness | 15 |
| 02 | [Tail latency beats the average](02_requirements/README.md) | p50/p95/p99, latency SLOs | 15 |
| 03 | [Normalize or embed?](03_models/README.md) | Relational joins, document embedding, update anomalies | 15 |
| 04 | [Index the query, not every column](04_storage/README.md) | B-tree indexes, composite indexes, query plans | 15 |
| 05 | [Evolve a message without breaking readers](05_encoding/README.md) | Backward/forward compatibility, additive fields, defaults | 15 |
| 06 | [Read your own writes](06_replication/README.md) | Asynchronous replication, stale reads, session guarantees | 20 |
| 07 | [Find the hot shard](07_sharding/README.md) | Range vs hash partitioning, workload skew, hot keys | 15 |
| 08 | [Prevent lost updates and partial transfers](08_transactions/README.md) | Atomic read-modify-write, transaction boundaries, rollback | 20 |
| 09 | [Retry a request with an unknown outcome](09_faults/README.md) | Partial failure, timeout, retry, idempotency keys | 15 |
| 10 | [Intersecting majorities: reads and leader votes](10_consensus/README.md) | Quorums, version order, fixed-term voting, availability limits | 20 |
| 11 | [Map, shuffle and reduce](11_batch/README.md) | Batch aggregation, partitioning, shuffle, reduction | 15 |
| 12 | [Handle out-of-order events with a watermark](12_stream/README.md) | Event time, tumbling windows, watermark, late-event policy | 20 |
| 13 | [Reconcile a materialized view](13_derived_state/README.md) | Derived state, idempotent replay, end-to-end correctness | 20 |
| 14 | [Measure subgroup error rates](14_ethics/README.md) | Predictive analytics, subgroup disparities, data minimization | 15 |

**Estimated total: 235 minutes (3.9 hours).** Excludes lectures; actual timing varies.

Run all completed starters: python check.py all

Run all reference checks: python check.py all --solution
