---
type: Reference
title: The types of learning and how they connect
description: What kinds of notes exist, what each one must contain, and which links between them make sense.
---

# The types of learning and how they connect

"Ontology" is a big word for a simple idea: **agree on what kinds of things we know, and how they relate.** Then everyone, person or agent, puts the same thing in the same place.

## The family tree

```mermaid
flowchart TD
    L[A learning] --> K[Knowledge<br/>What is true]
    L --> M[Memory<br/>What happened, and when]
    L --> P[Playbook<br/>How to do it]
    L --> J[Judgment<br/>What to choose]
    K --> K1[table]
    K --> K2[join]
    K --> K3[metric]
    K --> K4[term]
    K --> K5[business]
    K --> K6[convention]
    K --> K7[entity]
    K --> K8[lineage]
    M --> M1[event]
    M --> M2[understanding]
    M --> M3[expectation]
    M --> M4[watch]
    P --> P1[steps]
    J --> J1[choice]
```

## Which kind is it?

| Ask this | If yes, it is | Example |
|---|---|---|
| Does it describe where data sits, and what one row means? | **table** | Spending by team |
| Does it say how two tables fit together? | **join** | Match spending to team owners |
| Is it a number with a sum behind it? | **metric** | Gross profit |
| Is it a word people may misread? | **term** | Forecast, revision, actual |
| Does it explain how the business works, in any period? | **business** | Earlier start dates pull cost forward |
| Is it a rule someone already decided? | **convention** | Which source wins |
| Is it a part of the business, and what belongs to it? | **entity** | Google Services, Cloud and Other Bets |
| Does it show how a number travels from its source to the report? | **lineage** | From the press release to the table to the sentence |
| Did it happen once, at a known time? | **event** | Hiring dates moved in Q4 2026 |
| Is it our best explanation for now, which may change? | **understanding** | Why Shop revenue is lower |
| Do we believe it will happen, by a date? | **expectation** | Group A returns by the next lock |
| Is it a question we must come back to? | **watch** | What explains the $150M? |
| Is it a way to do a piece of work? | **steps** | Check dates and offsets |
| Does it help someone choose between options? | **choice** | What deserves the headline |

## Pairs people mix up

| Pair | The difference |
|---|---|
| Business and event | A business note is true in general. An event happened once. |
| Business and understanding | A business note is settled. An understanding is our best guess today. |
| Expectation and watch | An expectation says what **will** happen. A watch only asks. |
| Convention and choice | A convention is already decided, so follow it. A choice needs thinking each time. |
| Choice and steps | A choice says **whether**. Steps say **how**. |
| Table and metric | A table is where the data sits. A metric is what you work out from it. |
| Table and entity | A table is where data sits. An entity is the thing in the real business. |
| Join and lineage | A join connects two tables. A lineage follows one number through all its steps. |

**What about single columns?** Describe them in the table note. Give a column its own note only if it has a different owner, or changes at a different time.

**What about a driver?** "Hiring earlier raises cost now" is a **business** note. It explains how one thing moves another.

## How time works

| Kind | How long it lasts |
|---|---|
| Table, join, metric, term, convention, entity, lineage | Until someone changes the rule. Keep the old one for the old period |
| Business | Until new events show it no longer holds |
| Event | Always true, but only useful for a while |
| Understanding | Until better proof arrives |
| Expectation | Ongoing. It stays open until it is met, missed or dropped |
| Watch | Until it is answered |
| Choice | As long as the events it was learned from are still typical |

**A judgment must come from something that really happened.** So a choice links back to the memory notes it was learned from, with their dates. If it comes from a written policy instead, it must say so.

## How notes connect

| Link | Read it as | Example |
|---|---|---|
| `uses` | "I need this to make sense" | Choosing the headline **uses** the spending limit |
| `joins` | "I connect this table" | Spending to teams **joins** spending by team |
| `explains` | "I am a reason for this" | Earlier hiring **explains** a change in spending |
| `learned_from` | "This is where I came from" | A choice was **learned from** an event |
| `checks` | "I test this" | A playbook **checks** gross profit |
| `watches` | "I am waiting for this to move" | An expectation **watches** Shop revenue |
| `conflicts_with` | "We cannot both be right" | Two explanations for one change |

A link says two notes are related. **It does not prove that one caused the other.**

You can see every link on the [map](../../brain/sample-company/notes/graph.md) of each company.

## Rules the tool checks

A person changes these rules, with the same care as any other rule. Run `python3 code/tools/brain.py check` after a change.

```yaml
# Every note has these sections, plus the ones for its kind.
every_note: [In short, Where it helps, What would break this, Still unknown]

kinds:
  table:         {folder: knowledge, type: Knowledge, sections: [What one row means, Columns, When it is updated, Traps]}
  join:          {folder: knowledge, type: Knowledge, sections: [What it connects, How to join, How to check it]}
  metric:        {folder: knowledge, type: Knowledge, sections: [The sum, What it cannot tell you]}
  term:          {folder: knowledge, type: Knowledge, sections: [What it means, Examples]}
  business:      {folder: knowledge, type: Knowledge, sections: [How it works, How we know]}
  convention:    {folder: knowledge, type: Knowledge, sections: [The rule, Who decided]}
  entity:        {folder: knowledge, type: Knowledge, sections: [What it is, What belongs to it, What changed over time]}
  lineage:       {folder: knowledge, type: Knowledge, sections: [The path, What can go wrong]}
  event:         {folder: memory, type: Memory, sections: [What happened, Why it mattered]}
  understanding: {folder: memory, type: Memory, sections: [What we think now, What we thought before, What else could explain it]}
  expectation:   {folder: memory, type: Memory, sections: [What we expect, Why we expect it, How this ends]}
  watch:         {folder: memory, type: Memory, sections: [The open question, What would answer it, Who can answer]}
  steps:         {folder: playbooks, type: Playbook, sections: [What you need, Steps, How to check the result, If it fails]}
  choice:        {folder: judgment, type: Judgment, sections: [The choice, How to decide, Why, When not to use it]}

# Which links make sense: from these kinds, to these kinds.
links:
  uses:           {from: any, to: any}
  joins:          {from: [join], to: [table]}
  explains:       {from: [business, event, understanding], to: [metric, table, event, watch]}
  learned_from:   {from: [business, convention, understanding, expectation, steps, choice], to: [event, understanding, expectation, watch]}
  checks:         {from: [steps], to: [table, join, metric, understanding, lineage]}
  watches:        {from: [expectation, watch], to: [metric, table, term, business, event, entity]}
  conflicts_with: {from: any, to: any}

# Every learning guide has these sections.
guide_sections: [What this is, Proof you need, How to investigate, Questions to ask yourself, Keep apart,
                 What you may have missed, What it connects to, How long it lasts, Compare with the brain,
                 Ask a person when, Finished when, "What to write, and where", How it will be tested]
```
