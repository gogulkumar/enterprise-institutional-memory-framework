---
name: weekly-commentary
description: Draft the short weekly note that explains what changed in the spending and revenue forecast. Use when someone asks for the weekly forecast commentary or the weekly update.
---

# Write the weekly commentary

**The job:** tell finance leaders what changed this week and what they need to decide.

**The result:** a draft. A person decides what is sent.

## Before you start

Write down:

- the quarter and currency
- the deadline, and who makes the decision
- which files you may use, and their versions
- which forecasts you may compare

If a file you need is missing, say which one, who owns it, and when a person would have to take over to meet the deadline.

## Steps

1. **Read the numbers.** Check that the lines add up to the totals.
2. **List the changes.** Include small ones. Do not choose a headline yet.
3. **Look up the team's guidance.** Run this from the repo root, with the date of the review:

   ```bash
   python3 code/tools/brain.py find --task weekly-commentary --date 2026-12-14 --comparison latest_only
   ```

   Open each note it lists that could change your answer. If the tool is not available, use [the index](../../brain/sample-company/notes/index.md) and check the status and dates in each note yourself.
4. **Choose the headline.** Follow the judgment note on choosing the headline. Do not skip this step, even when the answer looks obvious.
5. **Check the facts behind it.** Follow the playbook that fits. Point to the file and row for every number.
6. **Write the draft.** Use short sentences. Keep what you know apart from what you think.

## What to hand over

- **Headline:** the change, and the decision needed, if there is one
- **Other changes:** one line each
- **Open questions:** what is missing, who can answer, by when
- **Sources:** the file and row for each number
- **Guidance used:** the name and version of each note that changed your draft, and what it changed

## Do not

- Read anything in `learning-runs/`, the ledger, `code/test-answers/` or any answer key. They hold ideas that are not approved yet, and test answers.
- Say a limit is broken when you could not check the limit.
- Give a reason that no source supports.
- Change the forecast, a source file or a brain note.

**You are done when** every number has a source, the totals add up and each open question has an owner.
