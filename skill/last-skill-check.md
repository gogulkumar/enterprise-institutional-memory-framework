---
type: Skill check
title: The last check of the skill
description: Who checked the learning skill last, the exact version they checked, and why each part changed.
fingerprint: 0e4eaa0182547fcf6c3b2c744467bdfc6e23ca7d8ef88d7c80cf4afe2bee850f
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
| "What this skill brings, and what the team brings" | The skill could push our own examples onto another team's work | L044 |
| Examples come from different fields, and are marked as made up | An agent could copy our finance rules | L069 |
| `start` and `learn` commands, with empty pages | A new team could not begin without our private files | - |
| A definition for each of the 14 kinds, with what it is not | The kinds were only explained with questions and examples | L022 |
| A used hidden case leaves the test set | A test could prove nothing | L106 |

## Result

- **No step was removed.** Our own finance examples in the prompts were replaced with examples from other fields.
- **A new team was tested:** the tests set up a support team from nothing and follow the whole path. That tests the **script**. Nobody has yet watched an AI agent use the skill for another team.
- Every prompt still has all its sections. The tool checks this.
- **Not done:** nobody has run the old and the new skill on the same cases. That needs a fixed set of tests, which does not exist yet (L111).

## How to update this page

1. Go through section 5 of [the learning skill checklist](checklist/learning-skill-checklist.md).
2. Compare the old and the new text. For each line removed, say where that job is done now.
3. Run `python3 code/tools/brain.py fingerprint skill`.
4. Put the new code, the date and your name at the top.

The fingerprint covers the skill, the prompts and the references. If one letter changes, the check command reminds you to look again.
