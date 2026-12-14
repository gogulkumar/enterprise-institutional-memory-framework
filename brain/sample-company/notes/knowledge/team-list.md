---
type: Knowledge
title: Team list
description: Team names and owners, with the dates each owner was in charge.
status: stable
sources:
  - {id: table, title: "Team list table", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/sample-company/tables/teams.csv", version: "7 December 2026"}
generated: {by: "human:finance-lead", at: "2026-10-05T09:00:00Z"}
verified: {by: "human:finance-lead", at: "2026-10-05T09:00:00Z"}
stale_after: "2027-06-30"
x-brain:
  kind: table
  subject: table.teams
  also_called: [teams table, team owners]
  version: 1
  owner: finance-lead
  scope: {level: team, jobs: [all]}
  comparison: any
  connected_to: []
---

# In short

This table gives each team's name and owner. A team gets a **new row** when its owner changes.

# What one row means

**One team, with one owner, for one stretch of time.** A team can have more than one row.

# Columns

| Column | What it means | Example |
|---|---|---|
| `team_id` | The team | T3 |
| `team_name` | The name people use | Operations |
| `owner` | Who was in charge | New operations lead |
| `owner_from` | First day in charge | 2026-12-01 |
| `owner_to` | Last day in charge. Empty means still in charge | |

# When it is updated

When an owner changes. The old row gets an end date and stays in the table.

# Traps

`team_id` alone does not point to one row. T3 has two.

# Where it helps

Finding who can answer a question or make a decision about a team's spending.

# What would break this

- Two owners share a team at the same time.
- Old rows are deleted when an owner changes.

# Still unknown

Who updates this table when a team is closed.
