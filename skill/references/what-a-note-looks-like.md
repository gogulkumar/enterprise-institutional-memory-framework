---
type: Reference
title: What a note looks like
description: The facts on top of every note, the sections below them, and the rules.
---

# What a note looks like

Every note is a normal text file in plain English. The facts **about** the note sit on top.

```yaml
---
type: Memory
title: A delayed customer is expected back        # a made-up example
description: One line that helps people and the agent find the note.
status: stable                      # draft, stable or deprecated
sources:                            # the documents behind it, with a link and a version
  - id: commitments
    title: Customer commitment schedule
    resource: "https://..."         # or "no link: the reason"
    version: "7 December 2026"
generated: {by: "human:NAME", at: "2026-12-10T10:00:00Z"}   # who added it, and when
verified: {by: "human:NAME", at: "2026-12-10T10:00:00Z"}    # who checked it, and when
stale_after: "2027-01-31"           # check it again on this day
x-brain:
  kind: expectation                 # one of the fourteen kinds
  subject: revenue.shop.return      # what it is about. One live note for each subject
  also_called: [customer return]    # words people use for it
  owner: NAME                       # who keeps it correct
  version: 1                        # goes up by one with each approved change
  scope: {level: job, jobs: [monthly-report]}   # who it helps: company, team or job
  comparison: any                   # or the one comparison it is allowed for
  valid: {from: "2026-12-07", to: "2027-03-31"}  # the days it applies to, if it has limits
  state: open                       # for expectations and watches
  expected_by: "2027-01-29"         # for expectations
  connected_to:                     # the notes it belongs with, and why
    - {note: /knowledge/revenue-by-line.md, how: watches, why: "Shop revenue should rise"}
---
```

A choice has one of these two as well:

- a `learned_from` link to a memory note, plus `learned_period` with the dates
- or `policy`, with the name of the written rule it comes from

Then the note itself. Every note answers these four questions, and each kind adds a few of its own:

| Section | The question |
|---|---|
| **In short** | What did we find? |
| **Where it helps** | Which work gets better, and how? |
| **What would break this** | When should we stop trusting it? |
| **Still unknown** | What do we not know? |

To start a new note with the right sections, run:

```bash
python3 code/tools/brain.py new expectation
```

The header follows the [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md), so other tools can read these notes too. Everything under `x-brain` is our own addition.

## Rules

1. One subject has one live note. Other notes link to it.
2. A note says where it came from, with a link and a version. A source on your own computer has no web link. Write `no link: local file examples/my-team/plan.csv`.
3. A story about one period goes in memory. A rule you can reuse goes in judgment.
4. Do not copy numbers the team can already look up. Keep only the few that explain a story.
5. No one edits a live note to teach the agent something new. Changes go through a [learning run](how-a-run-works.md).
