![The Institutional Learning Loop: notice, understand, prove, use](images/hero.svg)

<p align="center">
  <a href="#the-problem">The problem</a> ·
  <a href="#why-it-keeps-happening">Why it happens</a> ·
  <a href="#the-answer-a-learning-skill">The answer</a> ·
  <a href="#what-is-a-lesson">What is a lesson?</a> ·
  <a href="#a-real-lesson-from-start-to-end">A real lesson</a> ·
  <a href="#use-it-for-your-own-work">Use it</a>
</p>

---

## The problem

AI now writes a lot of our first drafts. And every week, someone has to correct them.

That would be fine, if the AI learned from it. **Too often, it does not.** It makes the same kind of mistake again, and the same person fixes it again.

![Each week the AI makes a mistake, a person corrects it, and the reason is lost](images/the-problem.svg)

Think about who makes these corrections. It is usually the person who knows the work best. They see what matters at a glance. But that knowledge is only in their head:

- When they are **busy**, the work waits.
- When they are **away**, the mistakes get through.
- When they **leave**, the knowledge leaves with them.

## Why it keeps happening

Because the AI sees **what** was changed. It does not see **why**.

Here is an example. An AI writes a weekly finance note. It starts with the biggest number: **revenue, up $180M**. The reviewer removes it and writes: **hiring cost, up $18M**.

Why choose the smaller number? Because the team had a spending limit, and the hiring cost pushed it over. Someone had to make a decision. The $180M changed nothing.

None of that is in the edit. So what can the AI learn?

| The usual fix | What goes wrong |
|---|---|
| Write a longer prompt | It holds only the rules you already thought of |
| Save every chat and file | Facts, guesses and old news get mixed together |
| Let the AI copy past edits | It now reports **every** hiring change, even when nobody needs it |
| Let the AI change its own rules | One wrong guess spreads into all later work, and nobody notices |

**What is missing is a way to learn the reason, check it, and keep it.**

## The answer: a learning skill

This project gives an AI agent that missing part. A **skill** is a set of instructions an agent can follow. This one teaches it **how to learn from people**, the way a good new colleague does:

| A good new colleague | The learning skill |
|---|---|
| Notices that their work was changed | Compares the draft with the final version |
| Wonders why, and looks into it | Searches the files for the reason, and for other explanations |
| Asks one good question | Asks a person only what the files cannot answer |
| Tries the lesson on the next case | Tests it on a case it has not seen |
| Checks with the boss before changing a rule | Needs a person to approve it |
| Writes it down for the others | Saves it as a lesson that people and agents can use |

We call the whole path the **Institutional Learning Loop**:

![Twelve steps in four phases: notice, understand, prove and use](images/the-learning-loop.svg)

Most changes are small and stop at step 2. Only a change with a reason worth keeping goes all the way.

## Learning from an independent assignment

The observer-agent branch also supports a private assignment exercise. Define the responsibility, develop the current Learning Profile and identify the evidence required. A fresh task agent attempts the work before seeing the reviewed answer. A separate reviewer traces successes and failures through available inputs, investigation choices, knowledge, judgment, writing, retrieval and execution. Only then does learning discovery propose the smallest warranted change.

The Learning Profile describes required competence; the attempt records observed performance; the Brain holds reusable approved guidance. These remain distinct. The profile stays open to unfamiliar problems, and direct teaching or source study can still use a shorter route.

After opening an ordinary learning run, initialize its optional assignment records:

```bash
python3 code/tools/assignment.py init brain/my-team/learning-runs/LR-001
```

Follow [the assignment evidence contract](skill/references/assignment-evidence.md) to fill the setup, freeze the first attempt, review decision attribution and build a checked private preview. This route cannot release live notes. Structural checks do not establish analytical improvement; matched fresh-agent correction and unfamiliar-case tests are still required.

Five logical responsibilities use the existing note format: Knowledge, Playbooks, Judgment, Expectations and Memory. Expectations stay in the existing memory kinds; Playbooks distinguish investigation reasoning from execution mechanics. Existing records need no migration.

## What is a lesson?

A **lesson** is one thing your team knows, written on one page, with proof.

There are four families. The difference matters, because each one is learned, checked and forgotten in its own way.

![Knowledge, memory, playbooks and judgment](images/what-it-can-learn.svg)

| Family | What it means | Example | How long it lasts |
|---|---|---|---|
| **Knowledge** | Something that is true until someone changes it | "An active customer bought something in the last 90 days" | Until the rule changes |
| **Memory** | Something that belongs to a time | "The supplier was late in March" | Depends on the kind, see below |
| **Playbook** | How to do a piece of work, step by step | "How to check a total before you send it" | Until a tool or a step changes |
| **Judgment** | How to choose when there is more than one option | "When is a small change worth the first line?" | Until real cases no longer agree |

### The four kinds of memory

| Kind | What it means | Example |
|---|---|---|
| **Event** | It happened once, at a known time | "The supplier was late in March" |
| **Understanding** | Our best explanation today. It may change | "We think the new warehouse caused the delay" |
| **Expectation** | We believe it **will happen**, **by a date**, for **a reason** | "Deliveries are on time again by 1 June, because the warehouse is then complete" |
| **Open question** | We do not know yet, and must come back | "Why were only small orders late?" |

### Why expectations are special

An expectation is the only lesson that can be **checked against the future**. That makes it very useful:

- **It has a date**, so someone looks again, and it is not forgotten.
- **It ends clearly.** It is met, missed or closed.
- **When it is missed, the team learns the most.** The explanation behind it may be wrong too.

It is **not** a wish ("we want to grow"), a target ("sell 100 a day") or a rule ("we are closed on Sundays").

[All 14 kinds are defined here](skill/references/types-of-learning.md#definitions), with what each one is **not**.

## What makes a lesson good?

**It goes deep enough.** Copying an edit stops at level 1. A lesson you can trust reaches level 5.

![Five levels: see, understand, explain, tell apart and reuse](images/how-deep-it-learns.svg)

**Anyone can read it.** Each lesson is a page of plain English. It says where it came from, who checked it, when to check it again, and what would break it.

![A lesson with its kind, sources, links, reviewer and check date](images/what-a-lesson-looks-like.svg)

## How the parts work together

People stay in charge. The skill learns, the **brain** keeps the approved lessons, and the report agents use them.

![People, inputs, the learning skill, the brain, report agents and safety](images/the-ecosystem.svg)

---

## A real lesson, from start to end

Does it work outside of a story? We ran the loop on the **public earnings calls of a large company**. The question: *when a quarter has a big one-time cost, does the CFO show one profit margin, or two?*

![Notice, understand, predict, test and decide. The test proved the idea wrong](images/one-lesson-through-the-loop.svg)

**This is the result we are most proud of.** The idea looked right. Without a test, it would have been saved, and later reports would have used it. The loop stopped it first.

It also saved five **expectations** from the CFO, each with a date, and came back to check:

| What the CFO expected in 2025 | What happened | |
|---|---|---|
| Spending on equipment stays inside a narrow range | It did | ✅ Met |
| One business grows more slowly after an unusually strong year | It slowed down | ✅ Met |
| Sales and marketing cost rises at the end of the year | It rose | ✅ Met |
| Another business stays short of supply | The CFO said so again | ✅ Met |
| Depreciation grows slightly faster in Q4 | The number was not given | ⏳ Open |

The run kept 17 connected lessons. They are drafts until a person checks them. We do not name the company, and its figures are not in this repo.

---

## It works with your knowledge, not ours

This is the most important rule of the project. The skill brings a **way of learning**. It brings **no answers**.

![The skill brings the method. Your team brings the knowledge](images/yours-and-ours.svg)

- **It starts empty.** Nothing we learned from our own examples is in here.
- **It must not guess.** If your files are thin, it says what is missing.
- **It can tell you not to use it.** If your old way does as well, that is the honest result.

## Use it for your own work

It runs on any computer with Python 3.10 or newer. Your work can be a report, a support reply, a product text or anything else that a person reviews.

```bash
python3 -m pip install -r requirements.txt
python3 code/tools/brain.py start my-team
```

Put a draft and its reviewed version in `examples/my-team/`. Then open this folder in an AI agent that can read files, and say:

> Follow skill/SKILL.md. Learn from my draft and the reviewed version. Use only my files and my brief.

It should show what changed, give the most likely reason with proof, and ask you one clear question. [The full guide takes five minutes](guides/5-how-to-start.md).

**Your files stay out of the repo.** Git ignores `examples/` and `brain/`. Your AI tool still reads them, so use one your company allows.

## Find your way

| Folder | What you find there |
|---|---|
| **[guides](guides/1-the-problem.md)** | Short guides. [Start with your own work](guides/5-how-to-start.md) |
| **[skill](skill/SKILL.md)** | How the agent learns: the instructions, the prompts and [the checklists](skill/checklist/start-here.md) |
| **[report-agents](report-agents/write-report/SKILL.md)** | Agents that use your lessons to write and check your work |
| [code](code/tools/brain.py) | One script, the automation and the tests. Most people never need to open it |

## What is proven, and what is not

We would rather tell you now than let you find out later.

| | |
|---|---|
| ✅ **Works today** | The skill, the notes, the search, the approval rules and the protection. The scripts are tested from an empty start, the way you would use them |
| ✅ **Shown once** | The skill stopped its own wrong idea, on real data |
| ⏳ **Not proven yet** | That the work gets better with these lessons. Please test it on your own work |
| ❌ **Not built** | An agent that starts by itself. You start it |

We also checked the skill against 153 points, on our own made-up sample: 64 pass, 53 fail. [See what is missing](skill/checklist/results-2026-12-13.md).

**Start small.** Take one weekly report, read-only, next to your normal review. If a simple checklist works just as well, keep the checklist.
