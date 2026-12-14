---
type: Playbook
title: "Review a quarter"
description: "Steps to read a quarter's results before and after the call."
status: draft
sources:
  - {id: csv, title: "Quarterly results table", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/alphabet/quarterly_pnl.csv", version: "Q4 2023 to Q3 2026, from Alphabet's press releases"}
  - {id: q3, title: "Alphabet Q3 2025 earnings call", resource: "https://s206.q4cdn.com/479360582/files/doc_events/2025/Oct/29/2025_Q3_Earnings_Transcript.pdf", version: "29 October 2025, pages 9 to 13"}
generated: {by: "learning-skill/2", at: "2026-12-14T05:00:00Z"}
stale_after: "2027-12-14"
x-brain:
  kind: steps
  subject: review.quarter
  also_called: [quarterly review]
  version: 1
  owner: not named yet
  scope: {level: team, jobs: [all]}
  comparison: any
  connected_to:
    - {note: /knowledge/quarterly-results.md, how: checks, why: "step 1 ties the totals"}
    - {note: /knowledge/operating-margin.md, how: checks, why: "step 3 looks for one-time items"}
    - {note: /judgment/which-profit-to-use.md, how: uses, why: "for step 4"}
    - {note: /memory/cloud-supply.md, how: uses, why: "an open story to check each time"}
---

# In short

Read the numbers first. Write down what needs a reason. Then read the call and see which reasons were given.

# What you need

The results table, the one-time items table, the call, and the open expectations in this brain.

# Steps

1. **Check the totals.** The parts must add up to the whole.
2. **Work out the growth** of each line against the same quarter a year earlier.
3. **Look for one-time items.** Work out the margin with and without each one. Does the direction change?
4. **Compare operating income with net income.** If they tell different stories, look at other income.
5. **Open the expectations.** Is one of them due?
6. **Now read the call.** For each question, write the reason given, or "no reason given".
7. **Write down what the call left out.** A silence is worth a question. It is not proof.

# How to check the result

Each number has a row in the table. Each reason has a page in the call.

# If it fails

- **A number in the call is not in the table:** check if it leaves out a one-time item.
- **No reason was given:** say so. Do not make one up.

# Where it helps

Anyone who writes about Alphabet's results.

# What would break this

Alphabet changes its parts or stops giving a reason for its numbers.

# Still unknown

How well this works for another company.
