# AI can check your numbers. Who tells it what to check?

You can ask AI, "Did this start date move?" and get a good answer.

But the hard part was already done. **Someone had to notice that the date mattered.** Today, that someone is always you. Next week you will have to notice it again.

This repo is a way to teach an AI agent what your team looks for, so it can raise the right question **before you point it out**.

## The problem, in one story

An AI agent writes the weekly forecast note. It leads with the biggest number:

> Revenue +$180M.

The reviewer deletes that line and writes this instead:

> Operating expenses +$18M.

Why would $18M beat $180M?

The team had agreed on a spending limit, and it was $12M under it. New people are starting earlier than planned, which adds $18M. Now the team is **$6M over the limit**, and someone has to decide what to do.

The edit shows **what** changed. It does not show **why**. So what does the agent learn from it?

| What the agent does | What happens next week |
|---|---|
| Copies the edit | It reports every hiring change |
| Keeps sorting by size | It misses the same kind of problem again |
| **Learns the decision** | **It checks if any change breaks a limit the team agreed to** |

Most teams fix the draft and move on. The reason stays in one person's head. When that person is busy, or leaves, it is gone.

## What good learning looks like

The next week is different. Nobody mentions hiring or limits. A supplier will deliver early, which adds $9M. The team was $5M under its limit.

**Before:**

> Supplier expense rose $9M after the delivery date changed.

**After:**

> The earlier delivery puts quarterly spending $4M above the limit. Finance needs to decide whether to move the delivery or offset the cost elsewhere.

The first one reports a number. The second one tells you there is a decision to make.

Now change one fact: another cost falls by $9M. The limit is safe, so the agent should **stay quiet**. Knowing when not to speak is part of the lesson.

*These stories are made up. They show what we are aiming for, not test results. [You can run the test yourself](examples/practice-cases/README.md).*

## How it works

```mermaid
flowchart LR
    A[Agent writes a draft] --> B[A person edits it]
    B --> C[Agent finds out why]
    C --> D[Agent proposes one small change]
    D --> E{Does it help on a new case?}
    E -- No --> F[Keep things as they are]
    E -- Yes --> G{Does the owner approve?}
    G -- No --> F
    G -- Yes --> H[The team's brain is updated]
    H --> A
```

1. **The agent finds the reason.** It compares the draft with the edit and looks at the files behind it. It asks a person only what the files cannot answer.
2. **It proposes one small change.** The change is a short note in plain English.
3. **The change is tested on a new case.** If it does not help, it is dropped.
4. **A person approves it.** The agent can never approve its own idea.
5. **The next draft uses it.** If it causes trouble, the old note is still there.

People keep the numbers, the deadline and the final decision.

## What the agent remembers

The team's knowledge lives in one folder called the [brain](agent/brain/README.md). It holds four kinds of notes:

| Kind | The question it answers | Example |
|---|---|---|
| **Knowledge** | What does this mean? | What a spending limit is |
| **Memory** | What happened, and what is still open? | Hiring dates moved this quarter |
| **Playbooks** | How do we do this? | Steps to check dates and offsets |
| **Judgment** | What matters? | What deserves the headline |

Each note is a normal text file with a short header. The header says where the note came from, who checked it and when it applies. You can read every note without any special tool.

## Look around

| If you want to | Open |
|---|---|
| Understand the problem | [The problem](docs/1-the-problem.md) |
| See how an edit becomes a lesson | [How it learns](docs/2-how-it-learns.md) |
| Read the $18M story with all its files | [Learning run LR-042](agent/learning_runs/LR-042/run.md) |
| See how the agent picks its next question | [How it thinks](docs/3-how-it-thinks.md) |
| Know how to test if this is worth it | [How to prove it works](docs/4-how-to-prove-it.md) |
| Start with your own team | [How to start](docs/5-how-to-start.md) |
| Look up a word | [Simple word list](docs/words.md) |
| See the working parts | [Inside the agent](agent/README.md) |

## Try it

You need Python 3.10 or newer.

```bash
python3 -m pip install -r requirements.txt
```

Check that every note and link is in order:

```bash
python3 agent/tools/brain.py check
```

See which notes the agent would use for a weekly note:

```bash
python3 agent/tools/brain.py find --task weekly-commentary --date 2026-12-14 --comparison latest_only
```

Try to put the $18M lesson live. The tool will say **no**, because nobody has tested or approved it:

```bash
python3 agent/tools/brain.py release agent/learning_runs/LR-042
```

Then open this folder in an AI agent that can read files, and say:

> Follow agent/task-skills/draft-challenge/SKILL.md. Review examples/profit-review/draft.md. Do not open good-review.md.

Compare its answer with [a good review](examples/profit-review/good-review.md).

## What is ready, and what is not

| Part | State |
|---|---|
| Notes, skills and examples | Ready to read and try |
| Check, search, trial and release tool | Works, with tests |
| Watching files and tracking open work | Works, with tests. **Switched off** |
| Starting an AI agent by itself | Not built. You start the agent |
| Proof that the agent makes better decisions | **Not yet.** This is the first thing to test |

Start small: one weekly report, read-only, next to your normal review. If a simple checklist works just as well, keep the checklist.
