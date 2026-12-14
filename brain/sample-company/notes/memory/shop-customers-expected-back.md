---
type: Memory
title: A group of shop customers is expected back
description: One delayed customer group should return by the next forecast lock. Check it when Shop revenue moves.
status: stable
sources:
  - {id: commitments, title: "Customer commitment schedule", resource: "no link: made-up document for this example", version: "December 2026"}
generated: {by: "human:finance-lead", at: "2026-12-10T10:00:00Z"}
verified: {by: "human:finance-lead", at: "2026-12-10T10:00:00Z"}
stale_after: "2027-01-29"
x-brain:
  kind: expectation
  subject: revenue.shop.return
  also_called: [customer return, group A]
  version: 1
  owner: finance-lead
  scope: {level: job, jobs: [draft-challenge]}
  comparison: any
  valid: {from: "2026-12-07", to: "2027-03-31"}
  state: open
  expected_by: "2027-01-29"
  connected_to:
    - {note: /knowledge/revenue-by-line.md, how: watches, why: "Shop revenue should rise when the group returns"}
    - {note: /memory/why-shop-is-lower.md, how: learned_from, why: "we expect a return because we think it is only a delay"}
    - {note: /knowledge/forecast-words.md, how: uses, why: "being back in a forecast is not the same as real revenue"}
---

# In short

We expect customer group A to return by the next forecast lock, on 29 January 2027.

# What we expect

Group A is in the locked forecast again, with about the orders it delayed.

# Why we expect it

Its commitment schedule gives a later date. It does not cancel the orders.[^commitments]

# How this ends

| What we see | What we do |
|---|---|
| Group A is back in the locked forecast | Mark it **met**. Wait for actuals before saying the revenue came in |
| It is still missing at the lock | Mark it **missed**. Ask the owner, and check [why Shop is lower](why-shop-is-lower.md) again |
| The schedule changes the date | Set the new date. Keep the old date in the history |
| The group cancels | Mark it **closed**, and say why |

# Where it helps

The draft challenge. When Shop falls again, the reviewer can ask at once: "Is this the same group?" That saves a search and stops an old story from explaining a new problem.

# What would break this

- The fall is in a **different** customer group or period. Then this note says nothing about it.
- The customer signs a new commitment.

# Still unknown

The exact amount that will return.

[^commitments]: Customer commitment schedule, December 2026
