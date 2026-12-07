# Lab 11: Map, shuffle and reduce

**DDIA 2e, chapter 11: Batch Processing | 15 minutes**

**Concepts:** Batch aggregation, partitioning, shuffle, reduction

## Tasks

1. From the course root, run: python 11_batch/starter.py. Predict the result before running.
2. Implement reduce_partition(mapped) by summing all amounts per customer. The supplied map and shuffle send the same customer to one reducer. Rerun with different worker counts and compare results. The workers are simulated in one process.
3. Run: python check.py 11. Stop when the checks pass.

## Expected observation

Regardless of whether there are 1, 3 or 4 simulated workers, totals are A=43, B=28, C=10.

## Explain in one sentence

Why is the shuffle expensive on a cluster, and why must values for the same key meet or be combined later?

If stuck, consult solution.py. Verify it with: python check.py 11 --solution.
