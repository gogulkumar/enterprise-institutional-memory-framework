---
type: Playbook
title: Explain a change in profit
description: Steps to test a claim about why profit moved, and to separate what is proven from what is not.
status: stable
sources:
  - {id: review-steps, title: "Weekly review steps", resource: "no link: made-up document for this example", version: "2026 edition"}
generated: {by: "human:finance-lead", at: "2026-10-05T09:00:00Z"}
verified: {by: "human:finance-lead", at: "2026-10-05T09:00:00Z"}
stale_after: "2027-10-05"
x-brain:
  kind: steps
  subject: profit.check
  also_called: [profit change, profit bridge]
  version: 1
  owner: finance-lead
  scope: {level: job, jobs: [draft-challenge]}
  comparison: forecast_vs_forecast
  connected_to:
    - {note: /knowledge/gross-profit.md, how: checks, why: "step 1 ties the totals"}
    - {note: /knowledge/revenue-by-line.md, how: checks, why: "step 2 looks under a flat total"}
    - {note: /judgment/calling-it-a-saving.md, how: uses, why: "for the words you may use at the end"}
    - {note: /knowledge/which-source-wins.md, how: uses, why: "for when two sources disagree"}
---

# In short

Tie the totals, find the claim that matters most, then split the amount into proven and not proven.

# What you need

Both approved forecasts, the revenue table, the cost table and any dated schedule.

# Steps

1. **Check the total.** Does the change in revenue minus the change in cost equal the change in [gross profit](../knowledge/gross-profit.md)?
2. **Look under flat numbers.** A total of zero can hide a big rise and a big fall.
3. **Find the claim that matters most.** Which sentence would lead to a wrong decision if it were wrong?
4. **Open the proof for that claim.** For costs, start with the dates.
5. **Split the amount.** How much is proven? How much is still not explained?

Stop when another answer would not change the decision, or when time runs out.

# How to check the result

The proven part and the unexplained part must add up to the whole change.

# If it fails

- **Two sources disagree:** check versions, dates and scope. If they still disagree, show both to the owner.
- **The cost table is missing:** report the totals that tie, and leave the reason open.

# Where it helps

The draft challenge.

# What would break this

The company changes how it groups costs.

# Still unknown

Nothing important today.
