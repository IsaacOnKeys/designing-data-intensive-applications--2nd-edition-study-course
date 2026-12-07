# Lab 08: Prevent lost updates and partial transfers

**DDIA 2e, chapter 8: Transactions | 20 minutes**

**Concepts:** Atomic read-modify-write, transaction boundaries, rollback

## Tasks

1. From the course root, run: python 08_transactions/starter.py. Predict the result before running.
2. Implement increment(db) with one SQL UPDATE. Implement transfer(db,amount,fail=False), validating positive amounts, debiting A, optionally raising RuntimeError, and crediting B inside one transaction. The two stale reads in the baseline model an interleaving rather than real concurrent SQLite connections.
3. Run: python check.py 08. Stop when the checks pass.

## Expected observation

Unsafe writes produce counter 1 instead of 2. Atomic increments produce 2; a successful transfer yields A=70, B=50; an injected failure leaves both unchanged.

## Explain in one sentence

Which problem does atomic UPDATE prevent, and which problem does the transaction around debit and credit prevent?

If stuck, consult solution.py. Verify it with: python check.py 08 --solution.
