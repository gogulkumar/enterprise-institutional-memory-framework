---
name: compare-review
description: Compare a draft with the version a person reviewed, and decide if there is anything to learn. Use when a reviewed version arrives, before any learning starts.
---

# Compare a draft with its reviewed version

**The job:** find out why the two are different. Most differences need no learning.

**The result:** one line for each difference, and where it goes next. You do not write a lesson here.

## Before you start

Check that a person **confirmed** the version as reviewed. A newer file is not enough. If nobody confirmed it, stop and say so.

Use the draft that was sent, the reviewed version, and what people knew on that day.

## Steps

1. Establish what the original permitted evidence supports, preserving its availability cutoff; then list consequential differences from the confirmed reviewed version.
2. Search the brain for a note that explains it:

   ```bash
   python3 code/tools/brain.py find --task NAME-OF-THE-REPORT
   ```

3. Put each difference in one group:

| What you see | Group | What happens next |
|---|---|---|
| Only spelling or an isolated aesthetic preference changed | Style | Usually no durable learning; an explicitly prescribed recurring convention can use the short teaching route |
| A source was missing or late | Input | Tell the person who owns the source |
| A good note exists, but the search did not return it | Search | Fix the search |
| The note was returned, but the draft ignored it | Job instructions | Fix the skill of that job |
| The reviewer made a mistake | Question | Show the proof and ask |
| Nothing explains it, and it could matter again | **Learn** | Start [the learning skill](../../skill/SKILL.md) with this one difference |
| Nothing explains it, and it will not matter again | One time | Write it down. Nothing more |

Trace an issue backward through communicated meaning, writing handoff, findings, chosen checks and available inputs, then forward through its consequences. Several symptoms can share one cause. Mark each diagnosis supported, hypothesis or unresolved using observable evidence; do not infer the model's internal cause from its retrospective explanation. A later partner answer does not establish a failure at the original cutoff. Preserve supported successes, valid extra findings and competing explanations.

For the full independent assignment route, use [Turn 2](../../skill/lifecycle/turn2_comparison_and_audit.md) after its first attempt is frozen. Classification is not permission to acquire all learning kinds or publish a rule.

## What to hand over

A table with the difference, the group, and the proof. Then one sentence: "Learn from these: ..." or "**Nothing to learn this time.**"

## Do not

- Guess why the person made a change.
- Turn an isolated style preference into a lasting rule. An explicitly prescribed recurring convention can use the short teaching route.
- Read the ledger or `test-answers/`.

**You are done when** every difference has a group. "Nothing to learn" is a good result.
