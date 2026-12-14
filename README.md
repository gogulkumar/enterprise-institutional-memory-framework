![The Institutional Learning Loop: notice, understand, prove, use](images/hero.svg)

<p align="center">
  <a href="#why-it-matters">Why it matters</a> ·
  <a href="#the-learning-loop">The loop</a> ·
  <a href="#everything-around-it">The ecosystem</a> ·
  <a href="#what-it-can-learn">What it learns</a> ·
  <a href="#a-real-lesson-from-start-to-end">A real lesson</a> ·
  <a href="#try-it-in-two-minutes">Try it</a>
</p>

---

## Why it matters

Your AI writes the weekly note and leads with **revenue, up $180M**. Your reviewer replaces it with **hiring cost, up $18M**.

Why? Because the hiring cost pushed the team over a spending limit, and someone had to decide. The AI saw the edit. It never learned the **reason**. So next week, it gets it wrong again.

> Every team has people who just *know* what matters. That knowledge sits in their heads. When they are busy, the work waits. When they leave, it is gone.

**The Institutional Learning Loop turns that knowledge into lessons** that people can read, check and reuse, and that AI agents can follow.

| | Saving everything | Copying edits | **The learning loop** |
|---|---|---|---|
| Knows **what** changed | Yes | Yes | **Yes** |
| Looks for the **reason** | No | No | **Yes** |
| Tests it on something new | No | No | **Yes** |
| A person approves it | No | No | **Yes** |
| Checks it again when it gets old | No | No | **Yes** |

## The learning loop

Twelve steps, from the first signal to the last check. A lesson can stop at any step, and most signals should.

![Twelve steps in four phases: notice, understand, prove and use](images/the-learning-loop.svg)

| Phase | The question it answers | Read more |
|---|---|---|
| **Notice** | Is there anything to learn here? | [Compare a review](report-agents/compare-review/SKILL.md) |
| **Understand** | What is the reason, and what else could explain it? | [The learning skill](skill/SKILL.md) |
| **Prove** | Does it hold for something new? | [How a run works](skill/references/how-a-run-works.md) |
| **Use** | Who needs it, and is it still true? | [Nine scenarios](guides/6-scenarios.md) |

## Everything around it

The loop does not work alone. People, files, prompts and safety rules each have a part.

![People, inputs, the learning skill, the brain, report agents and safety](images/the-ecosystem.svg)

## What it can learn

Not every lesson is the same. A fact, an event and a decision are learned in different ways, so each one has [its own prompt](skill/prompts/judgment.md).

![Knowledge, memory, playbooks and judgment](images/what-it-can-learn.svg)

## How deep it learns

Seeing a change is easy. Knowing when the **same change** should be treated differently is hard. That is level 4, and copying an edit never gets there.

![Five levels: see, understand, explain, tell apart and reuse](images/how-deep-it-learns.svg)

Every run keeps [a map of what is still missing](skill/references/how-a-run-works.md), so a half-learned lesson is never sold as a full one.

## What a lesson looks like

No database and no secret format. Each lesson is a page of plain English, with the facts about it on top.

![A lesson with its kind, sources, links, reviewer and check date](images/what-a-lesson-looks-like.svg)

---

## A real lesson, from start to end

We ran the loop on the **public earnings calls of a large company**. The question: *when a quarter has a big one-time cost, does the CFO show one profit margin, or two?*

![Notice, understand, predict, test and decide. The test proved the idea wrong](images/one-lesson-through-the-loop.svg)

**This is the result we are most proud of.** The idea looked right. Without a test, it would have been saved, and later reports would have used it. The loop stopped it first.

It also wrote down what the CFO expected, and came back to check:

| What the CFO expected in 2025 | What happened | |
|---|---|---|
| Spending on equipment stays inside a narrow range | It did | ✅ Met |
| One business grows more slowly after an unusually strong year | It slowed down | ✅ Met |
| Sales and marketing cost rises at the end of the year | It rose | ✅ Met |
| Another business stays short of supply | The CFO said so again | ✅ Met |
| Depreciation grows slightly faster in Q4 | The number was not given | ⏳ Open |

The run kept 17 connected lessons. They are drafts until a person checks them. We do not name the company, and its figures are not in this repo.

---

## Try it in two minutes

You need two files: a draft, and the version your reviewer changed. Open this folder in an AI agent that can read files, and say:

> Follow skill/SKILL.md. Learn from these two files: **my-draft** and **my-reviewed-version**. Tell me what changed, what the reason could be, and what you still need to ask me.

A good answer does **not** copy the edit. It keeps what it saw apart from what it thinks, and it asks you one clear question.

**Want to write a lesson by hand?** This prints an empty one with the right sections:

```bash
python3 -m pip install -r requirements.txt
python3 code/tools/brain.py new expectation
```

## Find your way

| Folder | What you find there |
|---|---|
| **[guides](guides/1-the-problem.md)** | Short guides. **Start here** |
| **[skill](skill/SKILL.md)** | How the agent learns: the instructions, the prompts and [the checklist](skill/checklist/README.md) |
| **[report-agents](report-agents/weekly-commentary/SKILL.md)** | Agents that use the brain to write and check reports |
| [settings](settings/topics.md) | What a person decides: topics, briefs and jobs |
| [code](code/README.md) | Scripts and tests. Most people never need this |
| [images](images/) | The pictures on this page |

**Two folders stay on your own computer:** `examples/` holds your files, and `brain/` holds what the skill learned. They can contain private company information, so git ignores them.

## What is proven, and what is not

We would rather tell you now than let you find out later.

| | |
|---|---|
| ✅ **Works today** | The skill, the notes, the search, the approval rules and the protection. The scripts have 51 tests, most of which need our local sample files to run |
| ✅ **Shown once** | The skill stopped its own wrong idea, on real data |
| ⏳ **Not proven yet** | That reports get better with these lessons. This is the next test |
| ❌ **Not built** | An agent that starts by itself. You start it |

We also checked the skill against 153 points: 64 pass, 53 fail. [See what is missing](skill/checklist/results-2026-12-13.md).

**Start small.** Take one weekly report, read-only, next to your normal review. If a simple checklist works just as well, keep the checklist.
