# The brain

This folder is what the team knows. Everything in it has been approved by a person.

| Folder | The question it answers | Example |
|---|---|---|
| [knowledge](knowledge/) | What does this mean? | How a spending limit works |
| [memory](memory/) | What happened, and what are we still waiting for? | Hiring dates moved this quarter |
| [playbooks](playbooks/) | How do we do this? | How to check dates and offsets |
| [judgment](judgment/) | What matters, and when do we stop? | What deserves the headline |

Start with [index.md](index.md). It lists every note. A tool builds it, so do not edit it by hand.

## What a note looks like

Each note is a normal text file that anyone can read. A short header at the top holds facts about the note.

```yaml
---
type: Judgment                 # which of the four kinds it is
title: Choosing the headline
description: One line that helps the agent find the note.
status: stable                 # draft, stable or deprecated
sources:                       # where it came from
  - {id: guide, resource: "weekly commentary guide, 2026 edition"}
generated: {by: "human:finance-lead", at: "2026-10-05T09:00:00Z"}   # who wrote it, and when
verified: {by: "human:finance-lead", at: "2026-10-05T09:00:00Z"}    # who checked it
x-brain-subject: commentary.headline     # the topic
x-brain-tasks: [weekly-commentary]       # the jobs that use it, or [all]
x-brain-comparison: any                  # the comparison it is allowed for
x-brain-revision: 3                      # goes up by one with each approved change
---
```

Two more fields are there when needed:

- `x-brain-valid-from` and `x-brain-valid-to`: the first and last day the note applies.
- `stale_after`: the day someone should check the note again.

The header follows the [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md), so other tools can read these notes too. Fields that start with `x-brain-` are our own additions.

## Rules

1. One fact has one home. Other notes link to it.
2. A note says where it came from.
3. A story about one quarter goes in memory. A rule you can reuse goes in judgment.
4. Do not copy numbers the team can already look up. Keep only the few that explain a story.
5. No one edits a live note to teach the agent something new. Changes go through a [learning run](../learning_runs/README.md).
