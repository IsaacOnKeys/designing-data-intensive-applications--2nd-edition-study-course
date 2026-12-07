# Lab 07: Find the hot shard

**DDIA 2e, chapter 7: Sharding | 15 minutes**

**Concepts:** Range vs hash partitioning, workload skew, hot keys

## Tasks

1. From the course root, run: python 07_sharding/starter.py. Predict the result before running.
2. Implement route(key,strategy) for integer keys 0–99 and four shards. Range partitions contain 25 consecutive keys; hash partitions use stable_hash(key) modulo 4. Implement count_requests(keys,strategy) returning four counts. Compare range-skewed and single-hot-key workloads.
3. Run: python check.py 07. Stop when the checks pass.

## Expected observation

Range routing concentrates all 100 range-skewed requests on shard 3. Hashing distributes them but cannot split the 70 requests for the same hot key.

## Explain in one sentence

Why can hashing distribute different keys but not the traffic from one highly popular key?

If stuck, consult solution.py. Verify it with: python check.py 07 --solution.
