---
type: Knowledge
title: Joining spending to team owners
description: How to match each spending row to the person in charge on that day, without counting money twice.
status: stable
sources:
  - {id: spending, title: "Spending by team table", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/sample-company/tables/spending_by_team.csv", version: "v7, 7 December 2026"}
  - {id: teams, title: "Team list table", resource: "https://github.com/gogulkumar/enterprise-institutional-memory-framework/blob/main/examples/sample-company/tables/teams.csv", version: "7 December 2026"}
generated: {by: "human:finance-lead", at: "2026-10-05T09:00:00Z"}
verified: {by: "human:finance-lead", at: "2026-10-05T09:00:00Z"}
stale_after: "2027-06-30"
x-brain:
  kind: join
  subject: join.spending_to_teams
  also_called: [spending join, who owns this spending]
  version: 1
  owner: finance-lead
  scope: {level: team, jobs: [all]}
  comparison: any
  connected_to:
    - {note: /knowledge/spending-by-team.md, how: joins, why: "the money"}
    - {note: /knowledge/team-list.md, how: joins, why: "the owner"}
---

# In short

Match on the team **and** on the date. If you match on the team only, some spending is counted twice.

# What it connects

| From | To | How many match |
|---|---|---|
| [Spending by team](spending-by-team.md) | [Team list](team-list.md) | Each spending row matches exactly one owner |

# How to join

The team must be the same, and the forecast date must fall inside the owner's dates.

```sql
SELECT s.team_id, t.team_name, t.owner, s.amount_musd
FROM spending_by_team AS s
JOIN teams AS t
  ON  s.team_id = t.team_id
  AND s.as_of_date >= t.owner_from
  AND (s.as_of_date <= t.owner_to OR t.owner_to IS NULL)
WHERE s.version = 'v7' AND s.quarter = '2026-Q4';
```

In some databases an empty `owner_to` loads as empty text and not as `NULL`. Check this first, or current owners will disappear.

# How to check it

The total must be the same before and after the join. For version v7 it is $406M. If you match on the team only, you get $512M, because Operations has two owner rows.

# Where it helps

Any job that must name who can decide about a team's spending.

# What would break this

- An owner's dates overlap, or leave a gap. Then a row matches two owners, or none.
- Either table changes its columns.

# Still unknown

Nothing important today.
