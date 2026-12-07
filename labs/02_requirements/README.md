# Lab 02: Tail latency beats the average

**DDIA 2e, chapter 2: Defining Nonfunctional Requirements | 15 minutes**

**Concepts:** p50/p95/p99, latency SLOs

## Tasks

1. From the course root, run: python 02_requirements/starter.py. Predict the result before running.
2. Implement percentile(values,p) with nearest rank: sort, select one-based rank ceil(p/100 × n). Reject empty samples and p outside (0,100]. Implement meets_slo(values,threshold_ms) as p99 <= threshold_ms. Rerun to compare workloads at 100 ms.
3. Run: python check.py 02. Stop when the checks pass.

## Expected observation

Both means are 20 ms; p99 is 20 ms for the uniform sample and 510 ms for the skewed sample. Only the uniform sample meets the 100 ms SLO.

## Explain in one sentence

Why can average response time conceal unacceptable latency for some users?

If stuck, consult solution.py. Verify it with: python check.py 02 --solution.
