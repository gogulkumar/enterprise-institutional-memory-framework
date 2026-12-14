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

*This story is made up. It shows the goal, not a test result.*

## A real example: the idea that failed

We ran the skill on **Alphabet's public earnings calls**. In one quarter, the CFO showed the profit margin twice: with a $3.5B fine, and without it. After three calls, the skill had an idea about when the CFO does that. It looked right.

Then we tested it on the next call. **It was wrong.** So it did not become a rule.

That is the point of this repo. An idea that fits the past is cheap. Here, it must also fit something new before anyone uses it. [Read the run](brain/alphabet/learning-runs/LR-101/run.md).

## What is in each folder

| Folder | What you find there |
|---|---|
| **[guides](guides/1-the-problem.md)** | Short guides. **Start here** |
| **[skill](skill/SKILL.md)** | How the agent learns: the instructions, the prompts and [the checklist](skill/checklist/README.md) |
| **[examples](examples/README.md)** | The files the skill reads: drafts, edits, tables and calls |
| **[brain](brain/README.md)** | What it learned, for each company, with the proof |
| **[report-agents](report-agents/weekly-commentary/SKILL.md)** | Agents that use the brain to write and check reports |
| [settings](settings/topics.md) | What a person decides: topics, briefs and jobs |
| [code](code/README.md) | Scripts and tests. Most people never need this |

```mermaid
flowchart LR
    I[examples<br/>files it reads] --> S[skill<br/>how it learns]
    S --> R[brain: learning-runs<br/>ideas, proof and tests]
    R -->|only if it passes<br/>and a person approves| B[brain: notes<br/>what the team knows]
    B --> W[report-agents<br/>do the work]
    W -->|a person edits the draft| I
```

**Who can do what:** the agent reads, drafts and proposes. A person owns the numbers, the approval and what is sent.

## What the agent remembers

| Kind | The question it answers | Example |
|---|---|---|
| **Knowledge** | What is true? | What a spending limit is, or how two tables join |
| **Memory** | What happened, and what do we expect? | Hiring dates moved this quarter |
| **Playbooks** | How do we do this? | Steps to check dates and offsets |
| **Judgment** | What should we choose? | What deserves the headline |

Each note is a plain text file. On top, it says who added it, where it came from, when it goes stale and what it connects to. [See one](brain/alphabet/notes/memory/equipment-spending-2026.md), or [see the map](brain/alphabet/notes/graph.md).

## Try it

You need Python 3.10 or newer.

```bash
python3 -m pip install -r requirements.txt
```

Check that every note and link is in order:

```bash
python3 code/tools/brain.py check
```

Ask what the team knows about headcount. It also finds the connected notes:

```bash
python3 code/tools/brain.py find --task weekly-commentary --date 2026-12-14 --comparison latest_only --subject headcount
```

Try to put the $18M lesson live. The tool will say **no**, because nobody has reviewed, tested or approved it:

```bash
python3 code/tools/brain.py release brain/sample-company/learning-runs/LR-042
```

Then open this folder in an AI agent that can read files, and say:

> Follow report-agents/draft-challenge/SKILL.md. Review examples/sample-company/profit-review/draft.md. Do not open good-review.md or the evaluation folder.

Compare its answer with [a good review](examples/sample-company/profit-review/good-review.md).

## What is ready, and what is not

| Part | State |
|---|---|
| Skill, prompts, notes and checklists | Ready to read and try |
| Script that checks, searches, tests and releases notes | Works, with tests |
| Alphabet notes | Drafts. No person has checked them |
| Watching files and tracking open work | Works, with tests. **Switched off** |
| Starting an AI agent by itself | Not built. You start the agent |
| Proof that an agent works better with these notes | **Not yet.** This is the first thing to test |
| Our own check against 153 points | 64 pass, 53 fail. [See what is missing](skill/checklist/results-2026-12-13.md) |

Start small: one weekly report, read-only, next to your normal review. If a simple checklist works just as well, keep the checklist.
