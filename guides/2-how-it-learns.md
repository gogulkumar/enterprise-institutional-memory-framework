# How it learns

> Copying an edit is not learning. Learning is knowing when the same edit would be wrong.

We follow the $18M story from the [README](../README.md). The real files are in [LR-042](../brain/sample-company/learning-runs/LR-042/run.md).

## 1. Choose the decision to improve

"Learn this" is too wide. The agent first names one decision. Here it is: which change goes first in the weekly note?

## 2. Save the starting point

What does today's guidance say? It says to sort by size. Is there already a rule about limits? No. If there were one, the agent would find out why it was missed, and would not write a second one.

## 3. Find the reason

The agent opens the hiring plan and the spending limit. The sums show the team is now $6M over.

It keeps three things apart:

- **Proven:** the change puts the team over the limit.
- **Told by a person:** the owner had to decide about the hiring dates.
- **Unknown:** why the $180M line was removed.

First it decides what **kind** of learning this is, from a list of [fourteen kinds](../skill/references/types-of-learning.md). Each kind has a guide. Here there are two learnings: an event (the hiring dates moved) and a choice (what goes first).

The unknown stays unknown. The agent does not invent a reason.

## 4. Ask one good question

Not "Can you explain this?" but:

> "Earlier starts seem to put us $6M over the limit. What decision did that create?"

The agent did its homework first, so the person can answer in one line.

## 5. Propose one small change

The story and the rule go to different places.

| What | Where it goes | How long it is useful |
|---|---|---|
| "Hiring added $18M in Q4 2026" | Memory | This quarter |
| "Check if a change breaks a limit" | Judgment | Every week, for any cost |

There is no rule about $18M, and no rule about hiring.

Before it goes on, the agent asks what it **missed**. The [coverage map](../brain/sample-company/learning-runs/LR-042/coverage.md) shows which parts are complete and which are still open.

## 6. Try to prove it wrong

Before the test, we write down what should happen:

| New case | The agent should |
|---|---|
| A supplier cost breaks the limit | Raise it |
| The same cost, balanced by another | Stay quiet |
| The limit is missing | Ask for it, and not claim it is broken |

## 7. Test, then decide

First, a reviewer who did not write the lesson checks that the agent understood it. They ask [five questions](../brain/sample-company/learning-runs/LR-042/questions.md) and open the proof.

Then two fresh sessions get the same case. One has the old note and one has the new note. A reviewer compares the drafts without knowing which is which.

Last, the owner decides. Explaining a decision to the agent is **not** the same as approving a new rule.

## If the new note is live, but nothing changes

Find the real cause first:

| What happened | What to fix |
|---|---|
| The note was not found | The search |
| The note was found but not used | The job instructions |
| The note was used and the result was still poor | The note |

Writing the same lesson again does not fix the first two.

Next: [How it thinks](3-how-it-thinks.md)
