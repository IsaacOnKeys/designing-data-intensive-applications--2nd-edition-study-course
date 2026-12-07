# Concept answer key

Read after answering the lab’s one-sentence question. These are sample answers, not the only correct wording.

**01.** A materialized summary trades freshness and maintenance cost for cheaper reads; the ledger remains authoritative.

**02.** The mean hides the tail; the p99 directly constrains the experience of nearly all requests under the chosen definition.

**03.** Embed a historical or frequently read snapshot when duplication is intentional; normalize mutable shared facts if current consistency matters.

**04.** The index allows the engine to locate a narrow key range rather than scan every row, at the cost of additional storage and maintaining the index.

**05.** Additive fields work here because old readers ignore unknown fields and new readers supply a valid default; removing or renaming a required field violates the contract.

**06.** A per-session lower bound constrains one client’s reads, not every other client or every replica.

**07.** Hashing distributes distinct keys, but identical keys deliberately route to the same owner.

**08.** An atomic increment prevents this stale-read overwrite pattern; a transaction prevents a partial debit or credit from committing.

**09.** The client cannot tell whether a timed-out request committed. Atomically storing its effect and ID allows the server to recognize duplicates even after recovery.

**10.** Strict majorities intersect, so if every member votes once, two different candidates cannot both win that term. A complete consensus protocol also needs rules for terms, log agreement, durability and recovery.

**11.** A shuffle moves intermediate data over the network in a real cluster; grouping by key requires routing or later combining all contributions for a given key.

**12.** A slower watermark admits more out-of-order events but increases latency and potentially the amount of state retained.

**13.** An authoritative log allows independent recomputation and repair; end-to-end corruption, integration bugs and incorrect assumptions are possible even when a processor is internally exactly-once.

**14.** An aggregate hides heterogeneous error rates. Investigate data, selection, thresholds, sample size and impacts before drawing fairness or causal conclusions.
