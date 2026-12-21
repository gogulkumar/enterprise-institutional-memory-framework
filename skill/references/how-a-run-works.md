---
type: Reference
title: How a learning run works
description: The files in a run, how before and after are tied together, and how a change is approved.
---

# How a learning run works

A learning run is one folder that holds one investigation, from "why did this change?" to a decision.

Nothing here is live. The agent that writes drafts never reads this folder.

This page covers individual note review. If assignment.yaml exists, follow the [three turns](../../guides/8-assignment-learning.md) instead. The assignment uses its own audit, preview and verification records and cannot use this release process.

## What is in a run

Every file is plain English, with its facts on top.

| When | File | What it holds |
|---|---|---|
| Start | `run.md` | The question, the starting point, what we learned, and what is open |
| Start | `sources.md` | The files it may use, their versions, and what each one can and cannot prove |
| Start | `questions.md` | Five questions that check if the lesson was understood |
| Start | `before.md` | What the agent could do before learning. Never changed later |
| Middle | `evidence.md` | One card for each finding |
| Middle | `coverage.md` | What we set out to understand, and the gaps that are left |
| Middle | `proposed.md` | The exact new text for one brain note |
| Middle | `test-plan.md` | What should happen next time, written before the test |
| End | `after.md` | Fresh answers, side by side with the starting point |
| End | `decision.md` | The review, the test result and the owner's decision |

The correct answers are not here. They are in a separate folder for the tester, `test-answers/`.

To start a new run, with all its pages:

```bash
python3 code/tools/brain.py learn "a short title"
```

## How "before", "learning" and "after" are tied together

```mermaid
flowchart LR
    Q[Five questions] --> B[Answers before]
    Q --> A[Answers after]
    B --> G[Gaps]
    G --> E[Evidence cards]
    E --> P[Proposed note]
    E --> C[Coverage map]
    P --> A
    A --> S[Side by side]
    B --> S
    S -- still missed --> C
    C -- learn again --> E
    S -- better --> T[Test on new work]
```

The gaps in "before" decide what to study. The same questions come back in "after". Each better answer must point to the note that caused it.

## How a change is approved

There are three separate questions, and three separate answers.

| Question | Who answers |
|---|---|
| Did the agent understand the lesson? | A reviewer who did not write it |
| Does it make **new** work better? | A tester who does not know which version they are reading |
| May we use it? | The owner |

1. **Check understanding.** The reviewer asks the five questions, opens the proof, checks the coverage map and writes the result in `decision.md`. A high score does not replace missing proof. A simple fact, such as a corrected definition, can skip this step if the reviewer says why.
2. **Test it.** Two fresh sessions get the same new case. One uses today's note. The other uses the proposed note. Everything else stays the same.
3. **Count both kinds of mistake:** problems missed, and warnings nobody needed.
4. **Decide.** Release it, change it or drop it. If both versions do equally well, there is no reason to change.

## How to release a change

Get the fingerprint of the proposed text. A fingerprint is a short code that changes if even one letter changes.

```bash
python3 code/tools/brain.py fingerprint brain/my-team/learning-runs/LR-001/proposed.md
```

The reviewer, the tester and the owner fill in the top of `decision.md`. Then run:

```bash
python3 code/tools/brain.py release brain/my-team/learning-runs/LR-001
```

The tool says no if:

- nobody reviewed it, the proof was not opened, or a problem is still open
- the test did not pass
- the owner has not approved it
- the text changed after it was reviewed, tested or approved
- the author is also the reviewer, the tester or the owner
- the live note changed after the proposal was written, or a "new" note already exists
- the new note breaks a rule in the [types of learning](types-of-learning.md)

When it says yes, it records who approved it in `approvals.md`. It also saves the old note in `brain/<company>/notes/history/`, puts the new one in place, and rebuilds the list and the map.

## How to go back

If a new note causes problems, bring back the one before it:

```bash
python3 code/tools/brain.py undo brain/my-team/notes/judgment/my-note.md --by human:NAME
```

The tool checks that the old text is exactly the text that was approved.

## What protects an approved note

When a note is approved, its fingerprint is saved. If someone changes the note by hand, the fingerprint no longer matches. The check reports it, and the search stops using it.

**What the tool cannot do:** it cannot prove who typed a name, in `decision.md` or after `--by`. Someone could also change the note **and** its saved fingerprint. Use pull requests and limit who can merge them.
