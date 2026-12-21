---
name: write-report
description: Write a draft of a regular report or update, using the team's own brief and approved lessons. Use when someone asks for a report, a summary or a weekly or monthly update.
---

# Write a report

**The job:** tell the readers what they need to know and decide. The team's brief says who they are.

**The result:** a draft. A person decides what is sent.

## Before you start

Read the team's `brief.md` in `brain/<team>/`. It says who reads the report, which files you may use and what good looks like. If the brief is empty, ask these three things first: Who reads it? What do they decide with it? Which files may I use?

If a file is missing, say which one, who owns it, and when a person must take over to meet the deadline.

## Follow the story across updates

Start with the reader’s decision. Check prior expectations against current evidence even in a quiet week. Separate offsetting drivers. A forecast can change without the event occurring. Ask for operational confirmation where the numbers only establish a relationship. Close settled issues and retain only relevant history. Revisit these duties as findings emerge.

For a private attempt follow [Turn 1](../../skill/lifecycle/turn1_execution_and_audit.md) using only the supplied packet. Return the draft, evidence, open questions and observable decision summaries to the coordinator for freezing. The coordinator owns the run directory.

## Checks to use as needed

1. **Read the files.** Check that the parts add up to the totals.
2. **List what is new or different.** Include small things. Do not choose the main point yet.
3. **Look up the team's lessons.** Use the name of this report:

   ```bash
   python3 code/tools/brain.py find --task NAME-OF-THE-REPORT
   ```

   Open each note that could change your answer.
4. **Develop the direction and choose the main point.** Use the agreed responsibility and current Learning Profile when available. Relevant history and open expectations may change which question matters. Retrieve guidance as consequential observations emerge, test applicability and inspect discriminating evidence. If no learned note fits, make and verify a bounded choice using general competence and permitted sources. Explain consequential uncertainty; ask only for missing facts, authority or owner decisions that the evidence cannot settle. Do not borrow a team rule from the skill's examples.
5. **Check the facts behind it.** Point to the file and place for every number and claim.
6. **Write the draft.** Use short sentences. Keep what you know apart from what you think.

At writing and verification, preserve qualifications established during analysis. Reopen a specific check if a proposed sentence exceeds the evidence. A forecast change is not proof of an actual outcome; an earlier generated explanation is not its own source. Missing persistence or specialist isolation does not block otherwise authorized delivery.

## What to hand over

- The draft
- **Open questions:** what is missing, who can answer, by when
- **Sources:** the file and place for each number
- **Lessons used:** the name and version of each note that changed the draft, and what it changed. Write "none" if there was none

## Do not

- Read `learning-runs/`, the ledger or `test-answers/`. They hold ideas that are not approved yet, and test answers.
- Give a reason that no source supports.
- Change a source file or a note.

**You are done when** every claim has a source and each open question has an owner.
