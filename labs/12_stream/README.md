# Lab 12: Handle out-of-order events with a watermark

**DDIA 2e, chapter 12: Stream Processing | 20 minutes**

**Concepts:** Event time, tumbling windows, watermark, late-event policy

## Tasks

1. From the course root, run: python 12_stream/starter.py. Predict the result before running.
2. Implement WindowCounter.ingest(event_time,amount). Use ten-second half-open windows [0,10), [10,20), etc. The watermark before an event is max_seen minus five seconds. Reject events strictly behind it, record them in late, and return False. Otherwise update the window total and max_seen, and return True. Reject negative timestamps. Real engines have more complex watermark policies and may emit late corrections.
3. Run: python check.py 12. Stop when the checks pass.

## Expected observation

Windows beginning 0, 10 and 20 have totals 15, 23 and 7. The event at time 4 arrives behind watermark 16 and is rejected; the event exactly at 16 is accepted.

## Explain in one sentence

What trade-off do you make by increasing the amount of out-of-order data you allow?

If stuck, consult solution.py. Verify it with: python check.py 12 --solution.
