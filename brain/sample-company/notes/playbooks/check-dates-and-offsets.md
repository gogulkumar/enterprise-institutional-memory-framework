---
type: Playbook
title: Check dates and offsets
description: Steps to find out if a spending change is real, only moved in time, or balanced by something else.
status: stable
sources:
  - {id: review-steps, title: "Weekly review steps", resource: "no link: made-up document for this example", version: "2026 edition"}
generated: {by: "human:finance-lead", at: "2026-10-05T09:00:00Z"}
verified: {by: "human:finance-lead", at: "2026-10-05T09:00:00Z"}
stale_after: "2027-10-05"
x-brain:
  kind: steps
  subject: spending.check
  also_called: [offset, offsets, net change]
  version: 1
  owner: finance-lead
  scope: {level: team, jobs: [all]}
  comparison: any
  connected_to:
    - {note: /knowledge/spending-limit.md, how: checks, why: "step 4 compares the change with the limit"}
    - {note: /knowledge/start-dates-move-cost.md, how: uses, why: "step 2 looks for a moved date"}
    - {note: /knowledge/which-source-wins.md, how: uses, why: "for when the plan and the table disagree"}
---

# In short

Find the change, look for a moved date, look for anything that balances it, then compare with the limit.

# What you need

The spending table, the dated plan behind the change, and the approved limit for the quarter.

# Steps

1. **Find the change.** Which line moved, and by how much?
2. **Open the dated plan.** Did a start date, delivery date or bill move?
3. **Look for offsets.** Did anything else go down in the same quarter? Add it all up. This is the net change.
4. **Compare with the [limit](../knowledge/spending-limit.md).** The cushion before, minus the net change, gives the cushion now.

Stop when you can say if the limit is affected.

# How to check the result

The lines must add up to the total in the forecast. The change in the plan must match the change in the table.

# If it fails

- **A file is missing:** name it and its owner. Do not fill the gap with a guess.
- **The totals do not match:** check that both files use the same version and quarter.

# Where it helps

Any job that explains a spending change.

# What would break this

The plan and the spending table stop using the same quarters or teams.

# Still unknown

Nothing important today.
