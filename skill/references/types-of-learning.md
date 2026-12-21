---
type: Reference
title: Five drawers and their note kinds
description: Five drawers and their note kinds
---

# Five drawers and their note kinds

Knowledge holds definitions, formulas and fixed conventions. Expectations holds active commitments, inferences and open watches. Memory holds resolved historical experience with known-then and known-now separated. Playbooks holds execution recipes and conditional investigation methods. Judgment holds conditional selection, ranking, omission and escalation.

## Definitions

| **table** | Row meaning, keys and refresh contract | Raw source rows |
| **join** | Matching rules and cardinality checks | An unchecked merge |
| **metric** | Definition, formula and exclusions | A current period value |
| **term** | A scoped meaning | A guessed convention |
| **business** | Supported operating relationship | An unexplained correlation |
| **convention** | Authorized fixed rule | A personal preference |
| **entity** | Identity and membership boundaries | A data table |
| **lineage** | Source-to-output transformations | The reported value |
| **event** | Resolved dated event | An open forecast |
| **understanding** | Supported historical interpretation with uncertainty | Invented causal explanation |
| **expectation** | Active commitment or inference with settlement criteria | A formal baseline or passive target |
| **watch** | Open question with owner and expiry | A claim of recovery |
| **steps** | Repeatable checks or conditional investigation options | An unconditional sequence for every situation |
| **choice** | Conditional decision and reversing fact | A static definition |

## Which kind is it?

Classify by the future decision the note supports. Stable definitions go to Knowledge. Unsettled developments go to Expectations. Close evidence permits Memory. Methods go to Playbooks. Conditional communication and escalation go to Judgment. Scope, subject, source, deliverable, assignment and learned-via provenance complete the seven classification tags.

One event can support multiple distinct findings, but repeated descriptions do not create independent confirmations. Inspect current text and reverse dependencies before adding, merging or retiring. Legacy expectation files in Memory require an explicit reviewed migration to the Expectations drawer before new reuse. No automatic migration changes private data.

## Machine rules

```yaml
every_note:
- In short
- Where it helps
- What would break this
- Still unknown
kinds:
  table:
    folder: knowledge
    type: Knowledge
    sections:
    - What one row means
    - Columns
    - When it is updated
    - Traps
  join:
    folder: knowledge
    type: Knowledge
    sections:
    - What it connects
    - How to join
    - How to check it
  metric:
    folder: knowledge
    type: Knowledge
    sections:
    - The sum
    - What it cannot tell you
  term:
    folder: knowledge
    type: Knowledge
    sections:
    - What it means
    - Examples
  business:
    folder: knowledge
    type: Knowledge
    sections:
    - How it works
    - How we know
  convention:
    folder: knowledge
    type: Knowledge
    sections:
    - The rule
    - Who decided
  entity:
    folder: knowledge
    type: Knowledge
    sections:
    - What it is
    - What belongs to it
    - What changed over time
  lineage:
    folder: knowledge
    type: Knowledge
    sections:
    - The path
    - What can go wrong
  event:
    folder: memory
    type: Memory
    sections:
    - What happened
    - Why it mattered
  understanding:
    folder: memory
    type: Memory
    sections:
    - What we think now
    - What we thought before
    - What else could explain it
  expectation:
    folder: expectations
    type: Expectation
    sections:
    - What we expect
    - Why we expect it
    - How this ends
  watch:
    folder: expectations
    type: Expectation
    sections:
    - The open question
    - What would answer it
    - Who can answer
  steps:
    folder: playbooks
    type: Playbook
    sections:
    - What you need
    - Steps
    - How to check the result
    - If it fails
  choice:
    folder: judgment
    type: Judgment
    sections:
    - The choice
    - How to decide
    - Why
    - When not to use it
links:
  uses:
    from: any
    to: any
  joins:
    from:
    - join
    to:
    - table
  explains:
    from:
    - business
    - event
    - understanding
    to:
    - metric
    - table
    - event
    - watch
  learned_from:
    from:
    - business
    - convention
    - understanding
    - expectation
    - steps
    - choice
    to:
    - event
    - understanding
    - expectation
    - watch
  checks:
    from:
    - steps
    to:
    - table
    - join
    - metric
    - understanding
    - lineage
  watches:
    from:
    - expectation
    - watch
    to:
    - metric
    - table
    - term
    - business
    - event
    - entity
  conflicts_with:
    from: any
    to: any
guide_sections:
- What this is
- Proof you need
- How to investigate
- Questions to ask yourself
- Keep apart
- What you may have missed
- What it connects to
- How long it lasts
- Compare with the brain
- Ask a person when
- Finished when
- What to write, and where
- How it will be tested
```
