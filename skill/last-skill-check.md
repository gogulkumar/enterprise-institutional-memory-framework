---
type: Skill check
title: The last check of the skill
description: Who checked the learning skill last, the exact version they checked, and why each part changed.
fingerprint: 2c05668c3704f4eb63526025e21580cee04fa66d0eda4c9417dd52c3d9a3ad2b
checked_on: "2026-12-13"
checked_by: "The AI agent that wrote the skill. Not independent."
---

# The last check of the skill

## What changed, and why

| Change | The problem it fixes | Check |
|---|---|---|
| Five ways to start | The agent did a full study when one answer was enough | L013 |
| A fact and a choice are investigated separately | A definition could be used as a person's reason | L014 |
| "What kind of news is it?" | A short-term priority could become a lasting rule | L015 |
| A quick answer ends with its draft | It could be used again without a check | L016 |
| An example in each prompt where the obvious answer is wrong | The agent could force a lesson | L020 |
| "Who was this written for?" | A choice for one reader could be used for all | L029 |
| Hide a note while owners disagree | A disputed rule stayed in use | L039 |
| How to handle a corrected old report | The old view could be lost | L041 |
| Look for missing weeks, quiet weeks and copied text | A rule could come from loud weeks only | L104 |
| Links to private folders became plain text | They were broken in the public repo | - |
| A used hidden case leaves the test set | A test could prove nothing | L106 |

## Result

- **Nothing was removed.** We compared the old and the new text.
- Every prompt still has all its sections. The tool checks this.
- **Not done:** nobody has run the old and the new skill on the same cases. That needs a fixed set of tests, which does not exist yet (L111).

## How to update this page

1. Go through section 5 of [the learning skill checklist](checklist/learning-skill-checklist.md).
2. Compare the old and the new text. For each line removed, say where that job is done now.
3. Run `python3 code/tools/brain.py fingerprint skill`.
4. Put the new code, the date and your name at the top.

The fingerprint covers the skill, the prompts and the references. If one letter changes, the check command reminds you to look again.
