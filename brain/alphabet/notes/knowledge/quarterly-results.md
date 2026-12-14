---
type: Knowledge
title: "The quarterly results table"
description: "Where Alphabet's reported numbers for each quarter sit, and what can go wrong when you use them."
status: draft
sources:
  - {id: csv, title: "Quarterly results table", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/alphabet/quarterly_pnl.csv", version: "Q4 2023 to Q3 2026, from Alphabet's press releases"}
generated: {by: "learning-skill/2", at: "2026-12-14T05:00:00Z"}
stale_after: "2027-02-15"
x-brain:
  kind: table
  subject: table.quarterly_results
  also_called: [results table, quarterly numbers]
  version: 1
  owner: not named yet
  scope: {level: team, jobs: [all]}
  comparison: any
  connected_to:
    - {note: /knowledge/parts-of-alphabet.md, how: uses, why: "the columns follow the three parts of the business"}
---

# In short

One table holds Alphabet's reported results for twelve quarters, from Q4 2023 to Q3 2026.

# What one row means

**One quarter for the whole company.** The column `period`, such as `2025-Q3`, points to exactly one row.

# Columns

| Column | What it means |
|---|---|
| `search_other`, `youtube_ads`, `network`, `subscriptions_platforms_devices` | Revenue by type. Together they make `services_total` |
| `cloud`, `other_bets`, `hedging` | The rest of revenue. `hedging` can be negative |
| `oi_services`, `oi_cloud`, `oi_other_bets`, `oi_alphabet_level` | Operating income by part. Together they make `oi_total` |
| `other_income_expense_net` | Mostly gains and losses on shares Alphabet owns |
| `diluted_eps` | Profit for each share, in dollars |

Everything else is in millions of US dollars.

# When it is updated

After each earnings release, about four to five weeks after the quarter ends.

# Traps

- `services_total` already includes the four lines above it. Do not add them again.
- `revenues` and `total_revenues` are the same number.
- From Q2 2026, use `net_income_to_common` for profit per share, because preferred shares now get a dividend.
- The table has no column for one-time items. They are in a second table, `one_offs.csv`.

# Where it helps

Any review of a quarter. It gives the numbers before anyone reads the story told about them.

# What would break this

- Alphabet changes its parts, or moves a product from one part to another.
- An old quarter is reported again with new numbers.

# Still unknown

Depreciation and spending on equipment are not in this table.
