---
type: Learning guide
title: How to learn tables and how they join
description: Use when the agent must understand where data sits, what one row means, or how two tables fit together.
---

# How to learn tables and how they join

**Goal:** describe each table so well that a new person would not count anything twice.

## What this is

A **table** note says where data sits and what one row means. A **join** note says how two tables fit together. They are separate notes, because a join can break while both tables are fine.

## Proof you need

The table itself with real rows, its column list, the query people use today, and a total you can trust.

## How to investigate

1. **One row.** What does one row stand for? Say it in one sentence.
2. **The key.** Which columns together point to exactly one row? Count the rows to prove it.
3. **Each column.** What does it mean in business words? What unit? What does empty mean?
4. **Time.** Which date is when it happened, and which is when it was recorded?
5. **Versions.** Does the table keep old versions? What happens if you add them all up?
6. **The join.** Which columns match? Does a date also have to match? Can one row match many?
7. **The proof.** Compare the total before and after the join. Compare included rows with the final report.
8. **The opposite case.** Find rows that do **not** match. Why were they left out?

## Questions to ask yourself

- If I add up this whole table, is the answer true?
- Do two columns have the same name and a different meaning?
- Does an ID get used again for something new?
- What would a new person get wrong on day one?

### When the obvious answer is wrong

**Made-up example.** After a join, a school has twice as many students as last year. But some students have two addresses, and each row was counted twice.

## Keep apart

- What the column is **called**, and what it **holds**.
- A match that is always true, and one that was true in the sample only.

## What you may have missed

- Rows that arrive late, or change after the period closes.
- Filters hidden in the query people copy.
- A different time zone, currency or calendar.

## What it connects to

A join note `joins` two table notes. A metric `uses` the tables its sum comes from. An event can `explain` a strange row.

## How long it lasts

Until a column, a key or the update time changes. Check it again at least twice a year, and whenever a total stops matching.

## Compare with the brain

Is there already a note for this table? Add to it. Never make a second note for the same table.

## Ask a person when

Nobody can say what one row means, two tables give different totals, or you need access you do not have.

## Finished when

You can state the row, the key, every column you use, the traps and a total that proves the join.

One schema can establish a declared key. Test actual uniqueness and join coverage before relying on it. Compare with the current subject and return no change if already covered. Stage any proposed text privately for review.

## What to write, and where

One note for each table and one for each join, in `brain/<company>/notes/knowledge/`. Put the join condition in the note as a query people can copy. Do not copy the data.

## How it will be tested

Give a fresh agent the two tables and a question. It should get the trusted total. Then add a second matching row. It should notice the double count.
