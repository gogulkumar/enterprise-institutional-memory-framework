---
type: Judgment
title: "Which profit shows how the business did"
description: "Use operating income to describe the business. Use net income only with the reason next to it."
status: draft
sources:
  - {id: q1, title: "Alphabet Q1 2025 earnings call", resource: "https://s206.q4cdn.com/479360582/files/doc_financials/2025/q1/2025-q1-earnings-transcript.pdf", version: "24 April 2025, pages 8 to 11"}
  - {id: q3, title: "Alphabet Q3 2025 earnings call", resource: "https://s206.q4cdn.com/479360582/files/doc_events/2025/Oct/29/2025_Q3_Earnings_Transcript.pdf", version: "29 October 2025, pages 9 to 13"}
  - {id: q4, title: "Alphabet Q4 2025 earnings call", resource: "https://abc.xyz/investor/events/event-details/2026/2025-Q4-Earnings-Call-2026-Dr_C033hS6/", version: "4 February 2026, CFO remarks"}
  - {id: csv, title: "Quarterly results table", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/alphabet/quarterly_pnl.csv", version: "Q4 2023 to Q3 2026, from Alphabet's press releases"}
generated: {by: "learning-skill/2", at: "2026-12-14T05:00:00Z"}
stale_after: "2027-02-15"
x-brain:
  kind: choice
  subject: profit.choice
  also_called: [net income or operating income]
  version: 1
  owner: not named yet
  scope: {level: team, jobs: [all]}
  comparison: any
  learned_period: {from: "2025-04-24", to: "2026-02-04"}
  connected_to:
    - {note: /memory/share-gains-2025.md, how: learned_from, why: "three calls explained net income with gains on shares"}
    - {note: /knowledge/operating-margin.md, how: uses, why: "this is the number to lead with"}
---

# In short

To describe how Google's business did, use operating income. Give net income too, but always with the reason when the two tell different stories.

# The choice

Which profit number should a comment on the quarter lead with?

# How to decide

- **The two grow at about the same speed:** either one is fine.
- **They are far apart:** lead with operating income. Then give net income, and say what other income did.
- **They move in opposite directions:** say so in the first sentence. Q3 2026 is an example: operating income grew 30%, and net income fell 24%.

# Why

Gains and losses on shares can be larger than anything that happened in the business. In the Q1, Q2 and Q3 2025 calls, the CFO spoke about operating income and its reasons first, and about net income after that.

# When not to use it

- The question is about what shareholders earned. Then net income is the right number.
- A large one-time cost is inside operating income. Then operating income needs a reason too.

# Where it helps

The first line of any comment on Alphabet's results.

# What would break this

Alphabet sells the shares, so the gains stop. Or the CFO starts to lead with net income.

# Still unknown

- This comes from **one company and one CFO**. Other companies may do it differently.
- How far apart is "far apart"? We did not set a number, because nothing in the calls supports one.
