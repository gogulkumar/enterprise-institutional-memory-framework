---
type: Memory
title: A service start moved to April 2027
description: A later service start moved $350M of cost out of Q1 2027. It is not a saving.
status: stable
sources:
  - {id: schedule, title: "Service schedule", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/sample-company/profit-review/schedule.csv", version: "approved 11 December 2026"}
  - {id: cost, title: "Cost change table", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/sample-company/profit-review/cost-change.csv", version: "14 December 2026"}
generated: {by: "human:finance-lead", at: "2026-12-15T10:00:00Z"}
verified: {by: "human:finance-lead", at: "2026-12-15T10:00:00Z"}
stale_after: "2027-04-30"
x-brain:
  kind: event
  subject: event.service_start_2027_q1
  also_called: [service delay, storage service]
  version: 1
  owner: finance-lead
  scope: {level: job, jobs: [draft-challenge]}
  comparison: any
  valid: {from: "2026-12-15", to: "2027-06-30"}
  connected_to:
    - {note: /knowledge/start-dates-move-cost.md, how: uses, why: "the cost moved because a date moved"}
    - {note: /knowledge/gross-profit.md, how: explains, why: "this is $350M of the $500M rise"}
---

# In short

The data storage service starts in April and not in March. This moves $350M of cost from Q1 to Q2 2027.

# What happened

The approved schedule changed the start date from 1 March to 1 April 2027.[^schedule] The Q1 forecast went down by $350M as a result.[^cost]

# Why it mattered

A draft called the whole $500M rise in [gross profit](../knowledge/gross-profit.md) "better efficiency". Leaders could have planned around money that will still be spent.

# Where it helps

The draft challenge, for Q1 and Q2 2027. When Q2 cost goes up, this is the first reason to check.

# What would break this

The schedule changes again.

# Still unknown

Is the $350M already in the Q2 plan? Check, so it is not added twice.

[^schedule]: Service schedule, approved 11 December 2026
[^cost]: Cost change table, 14 December 2026
