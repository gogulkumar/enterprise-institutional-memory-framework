---
type: Knowledge
title: "From the press release to a sentence"
description: "How a reported number travels from the press release to a comment, and where it can change."
status: draft
sources:
  - {id: csv, title: "Quarterly results table", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/alphabet/quarterly_pnl.csv", version: "Q4 2023 to Q3 2026, from Alphabet's press releases"}
  - {id: one, title: "One-time items table", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/alphabet/one_offs.csv", version: "Q2 2024 to Q3 2026, from Alphabet's press releases"}
generated: {by: "learning-skill/2", at: "2026-12-14T05:00:00Z"}
stale_after: "2027-02-15"
x-brain:
  kind: lineage
  subject: lineage.results
  also_called: [where the number comes from]
  version: 1
  owner: not named yet
  scope: {level: team, jobs: [all]}
  comparison: any
  connected_to:
    - {note: /knowledge/quarterly-results.md, how: uses, why: "the table is the second step"}
---

# In short

A number starts in the press release, goes into our table, becomes a growth rate and ends in a sentence. It can change at two of those steps.

# The path

1. **Press release.** Alphabet publishes the quarter, next to the same quarter a year earlier.
2. **Results table.** We copy both quarters, in millions.
3. **Growth or margin.** We work it out from the table.
4. **Call.** The CFO says the rounded number and gives a reason.
5. **Comment.** We write the number and the reason, each with its source.

# What can go wrong

- **Step 3:** the call rounds. Q3 2025 operating income grew 9.5% in the table, and the CFO said 9%.
- **Step 4:** the call sometimes gives a number **without** a one-time item. That number is not in the table. Always say which one you use.

# Where it helps

When two people have different numbers for the same quarter.

# What would break this

Alphabet restates an old quarter.

# Still unknown

Nothing important today.
