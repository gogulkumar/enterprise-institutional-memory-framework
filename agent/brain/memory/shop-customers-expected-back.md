---
type: Memory
title: A group of shop customers is expected back
description: One delayed customer group should return by the next forecast lock. Check it when Shop revenue moves.
status: stable
sources:
  - {id: commitments, resource: "customer commitment schedule, December 2026 (fictional)"}
generated: {by: "human:finance-lead", at: "2026-12-10T10:00:00Z"}
verified: {by: "human:finance-lead", at: "2026-12-10T10:00:00Z"}
stale_after: "2027-01-31"
x-brain-subject: revenue.shop
x-brain-tasks: [draft-challenge]
x-brain-comparison: forecast_vs_forecast
x-brain-valid-from: "2026-12-07"
x-brain-valid-to: "2027-03-31"
x-brain-revision: 1
x-brain-memory-kind: expectation
---

# A group of shop customers is expected back

**What we expect.** Customer group A delayed its orders. We expect the group to return by the next forecast lock, on 29 January 2027.

**When to use this.** Shop revenue falls again and you need to know why.

**What to check.** Is it the same customer group and the same period? A fall in another group says nothing about group A.

**How this ends.**

- Group A is back in the locked forecast: close the forecast question. Wait for actuals before saying the revenue came in.
- Group A is still missing at the lock: say the expected return did not happen in the forecast, and ask the owner.
