# Lab 03: Normalize or embed?

**DDIA 2e, chapter 3: Data Models and Query Languages | 15 minutes**

**Concepts:** Relational joins, document embedding, update anomalies

## Tasks

1. From the course root, run: python 03_models/starter.py. Predict the result before running.
2. Implement customer_orders(db,customer_id) with a parameterized SQL JOIN. Return tuples (order_id, customer_name, amount), ordered by order_id. Compare the single relational name update to duplicated document fields.
3. Run: python check.py 03. Stop when the checks pass.

## Expected observation

One relational customer update changes the joined name in both orders; an embedded copy would have to be updated separately.

## Explain in one sentence

When would embedding customer data in each order be acceptable, and when would normalization be preferable?

If stuck, consult solution.py. Verify it with: python check.py 03 --solution.
