# Lab 14: Measure subgroup error rates

**DDIA 2e, chapter 14: Doing the Right Thing | 15 minutes**

**Concepts:** Predictive analytics, subgroup disparities, data minimization

## Tasks

1. From the course root, run: python 14_ethics/starter.py. Predict the result before running.
2. Implement false_positive_rates(rows). For every group, divide false positives by actual negatives. Return None for any group with no actual negatives. Compare aggregate and group-specific rates. This synthetic dataset is deliberately too small for real-world fairness conclusions.
3. Run: python check.py 14. Stop when the checks pass.

## Expected observation

Overall false-positive rate is 50%, masking A=25% and B=75%. C has no actual negatives, so its rate is undefined.

## Explain in one sentence

Why might an overall error rate hide harmful subgroup disparities, and why does this measure alone not establish fairness or causation?

If stuck, consult solution.py. Verify it with: python check.py 14 --solution.
