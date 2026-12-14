---
type: Knowledge
title: Spending by team
description: Where forecast spending for each team sits, and what one row means.
status: stable
sources:
  - {id: table, title: "Spending by team table", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/sample-company/tables/spending_by_team.csv", version: "v7, 7 December 2026"}
generated: {by: "human:finance-lead", at: "2026-10-05T09:00:00Z"}
verified: {by: "human:finance-lead", at: "2026-10-05T09:00:00Z"}
stale_after: "2027-06-30"
x-brain:
  kind: table
  subject: table.spending_by_team
  also_called: [spending table, team spending]
  version: 1
  owner: finance-lead
  scope: {level: team, jobs: [all]}
  comparison: any
  connected_to:
    - {note: /knowledge/forecast-words.md, how: uses, why: "every row is a forecast, not a result"}
---

# In short

This table holds the spending forecast for each team. Each forecast version adds a full new set of rows.

# What one row means

**One team, in one quarter, in one version of the forecast.** The three columns `version`, `quarter` and `team_id` together point to exactly one row.

# Columns

| Column | What it means | Example |
|---|---|---|
| `version` | Which forecast this row belongs to | v7 |
| `as_of_date` | The day that forecast was made | 2026-12-07 |
| `quarter` | The quarter the money belongs to | 2026-Q4 |
| `team_id` | The team. Its name is in the [team list](team-list.md) | T1 |
| `amount_musd` | Forecast spending, in millions of US dollars | 110 |

# When it is updated

Once a week, after the forecast is approved. Old versions stay in the table.

# Traps

- **Always choose one version.** If you add up the whole table, you count the same quarter twice.
- `as_of_date` is when the forecast was made. It is not when the money was spent.

# Where it helps

Any job that needs spending by team or by owner. It shows which team caused a change.

# What would break this

- A column is added, removed or changes its meaning.
- Teams are split or merged.
- The table starts to hold actuals as well as forecasts.

# Still unknown

Nothing important today.
