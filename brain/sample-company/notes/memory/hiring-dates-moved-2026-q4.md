---
type: Memory
title: Hiring dates moved earlier, Q4 2026
description: Earlier start dates added $18M and moved Q4 2026 spending from $12M under the limit to $6M over.
status: stable
sources:
  - {id: hiring-plan, title: "Hiring plan", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/sample-company/weekly-commentary/hiring-plan.csv", version: "7 December 2026"}
  - {id: spending, title: "Spending table with the approved limit", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/sample-company/weekly-commentary/spending.csv", version: "7 December 2026"}
  - {id: owner, title: "Owner's answer to question Q-018", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/sample-company/weekly-commentary/owner-answer.md", version: "9 December 2026"}
generated: {by: "human:finance-lead", at: "2026-12-10T10:00:00Z"}
verified: {by: "human:finance-lead", at: "2026-12-10T10:00:00Z"}
stale_after: "2027-01-31"
x-brain:
  kind: event
  subject: event.hiring_dates_2026_q4
  also_called: [hiring, headcount, start dates moved]
  version: 1
  owner: finance-lead
  scope: {level: job, jobs: [weekly-commentary]}
  comparison: any
  valid: {from: "2026-12-07", to: "2027-01-31"}
  connected_to:
    - {note: /knowledge/spending-limit.md, how: explains, why: "this is why the cushion was used up"}
    - {note: /knowledge/start-dates-move-cost.md, how: uses, why: "the cost moved because dates moved"}
---

# In short

Several people start earlier than planned. This put the Q4 forecast $6M over the spending limit.

# What happened

Earlier start dates added $18M to Q4 spending. Nothing else went down to balance it.[^hiring-plan] The forecast was $12M under the [limit](../knowledge/spending-limit.md). It is now $6M over.[^spending]

# Why it mattered

Someone had to decide whether to move some start dates back.[^owner]

# Where it helps

The weekly note, until the quarter closes. It explains the current position, so nobody has to investigate it again.

# What would break this

- A new hiring plan changes the dates again.
- Another cost falls and brings spending back under the limit.

# Still unknown

Will the dates change? Check the next hiring plan.

This is a story about one quarter. It does not mean every hiring change matters.

[^hiring-plan]: Hiring plan, 7 December 2026
[^spending]: Spending table with the approved limit, 7 December 2026
[^owner]: Owner's answer to question Q-018, 9 December 2026
