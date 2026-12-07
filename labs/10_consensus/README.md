# Lab 10: Intersecting majorities: consistent reads and leader votes

**DDIA 2e, chapter 10: Consistency and Consensus | 20 minutes**

**Concepts:** Quorums, version order, stale reads, availability limits

## Tasks

1. From the course root, run: python 10_consensus/starter.py. Predict the result before running.
2. Implement majority_read(responses,replica_count). Responses map distinct replica IDs to (version,value). Require strictly more than half of known members to respond; otherwise raise Unavailable. Return the response with highest version. Also implement elected(votes,candidate,replica_count): count votes for the candidate and require a strict majority. Votes map distinct replicas to their single vote within a fixed term. This toy model assumes a sequential writer, committed versions only, and no concurrent writes; it is NOT a consensus protocol or a general linearizable register.
3. Run: python check.py 10. Stop when the checks pass.

## Expected observation

Any two of A, B and C include a replica with version 2 in this scenario. Candidate X wins with votes A and B, while Y does not. With no majority the operation cannot proceed.

## Explain in one sentence

Why can two candidates not both obtain a strict majority in the same fixed term if each replica votes once? Why is this rule alone insufficient for a complete consensus protocol?

If stuck, consult solution.py. Verify it with: python check.py 10 --solution.
