---
name: compare-review
description: Compare a draft with the version a person reviewed, and decide if there is anything to learn. Use when a reviewed version arrives, before any learning starts.
---

# Compare a draft with its reviewed version

**The job:** find out why the two are different. Most differences need no learning.

**The result:** one line for each difference, and where it goes next. You do not write a lesson here.

## Before you start

Check that a person **confirmed** the version as reviewed. A newer file is not enough. If nobody confirmed it, stop and say so.

Use the draft that was sent, the reviewed version, and the numbers people had on that day.

## Steps

1. List each difference.
2. Search the brain for a note that explains it:

   ```bash
   python3 code/tools/brain.py find --task weekly-commentary --date 2026-12-14 --comparison latest_only --subject headline
   ```

3. Put each difference in one group:

| What you see | Group | What happens next |
|---|---|---|
| Only spelling, layout or style changed | Style | Nothing |
| A source was missing or late | Input | Tell the person who owns the source |
| A good note exists, but the search did not return it | Search | Fix the search |
| The note was returned, but the draft ignored it | Job instructions | Fix the skill of that job |
| The reviewer made a mistake | Question | Show the proof and ask |
| Nothing explains it, and it could matter again | **Learn** | Start [the learning skill](../../skill/SKILL.md) with this one difference |
| Nothing explains it, and it will not matter again | One time | Write it down. Nothing more |

## What to hand over

A table with the difference, the group, and the proof. Then one sentence: "Learn from these: ..." or "**Nothing to learn this time.**"

## Do not

- Guess why the person made a change.
- Start learning for a style change.
- Read the ledger, `code/test-answers/` or any answer key.

**You are done when** every difference has a group. "Nothing to learn" is a good result.
