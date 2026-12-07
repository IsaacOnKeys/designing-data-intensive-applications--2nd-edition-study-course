# Lab 09: Retry a request with an unknown outcome

**DDIA 2e, chapter 9: The Trouble with Distributed Systems | 15 minutes**

**Concepts:** Partial failure, timeout, retry, idempotency keys

## Tasks

1. From the course root, run: python 09_faults/starter.py. Predict the result before running.
2. Implement ChargeService.charge(request_id,amount,lose_reply=False). Apply each distinct request once and save its amount and receipt. Return the original receipt on retries. Reject a reused ID with a different amount or a nonpositive amount. If lose_reply, raise TimeoutError after applying or retrieving the receipt. The ledger is an in-memory, single-threaded simulation.
3. Run: python check.py 09. Stop when the checks pass.

## Expected observation

The unsafe retry charges 20 rather than 10. The same request ID with the safe implementation charges 10 once, regardless of the lost reply.

## Explain in one sentence

Why does a timeout not establish that the operation failed, and why must real deduplication records commit atomically with the effect?

If stuck, consult solution.py. Verify it with: python check.py 09 --solution.
