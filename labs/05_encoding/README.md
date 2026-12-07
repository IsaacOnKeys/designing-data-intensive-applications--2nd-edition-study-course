# Lab 05: Evolve a message without breaking readers

**DDIA 2e, chapter 5: Encoding and Evolution | 15 minutes**

**Concepts:** Backward/forward compatibility, additive fields, defaults

## Tasks

1. From the course root, run: python 05_encoding/starter.py. Predict the result before running.
2. Implement read_v2(payload) for both message versions. Return id, amount and currency; default currency to EUR when missing and ignore extra fields. Do not silently accept a renamed required field.
3. Run: python check.py 05. Stop when the checks pass.

## Expected observation

The v1 reader can read both versions. The v2 reader assigns EUR to v1 and reads USD from v2. The renamed amount field fails.

## Explain in one sentence

Why is adding an optional field compatible for these particular readers while renaming a required field breaks compatibility?

If stuck, consult solution.py. Verify it with: python check.py 05 --solution.
