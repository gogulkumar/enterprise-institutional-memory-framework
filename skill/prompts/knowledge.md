---
type: Learning guide
title: How to learn what is true
description: Use for sums, words, how the business works, and rules already decided. Tables have their own guide.
---

# How to learn what is true

**Goal:** explain a number, word, rule or part of the business well enough that a new person would use it correctly.

## What this is

Knowledge is true in any period until someone changes it. There are six kinds here. For tables and joins, use [the tables guide](tables.md).

| Kind | What to find out |
|---|---|
| **metric** | The sum, what goes in and out, and what it cannot tell you |
| **term** | What people mean by the word, and how it gets misread |
| **business** | How something works: when this moves, what else moves, and why |
| **convention** | What was decided, by whom, and from which date |
| **entity** | What a part of the business is, what belongs to it, and what moved in or out over time |
| **lineage** | How one number travels from its first source to the report, and where it changes on the way |

## Proof you need

The official definition, the file where the number is made, and an older version of both if one exists. For a business note, you also need real events that show it.

## How to investigate

1. Find the definition. Who owns it?
2. Do the sum yourself with real rows. Compare it with the final report.
3. Follow the number back to its first source. Note anything typed in by hand, or left out.
4. If this moves, what else must move?
5. Compare an older version. Did the meaning change? From which date?
6. If two sources disagree, check version, date and scope. Then ask which one wins.
7. Look for a case where it does **not** apply.

## Questions to ask yourself

- Could two good people read this in two ways?
- Is this true everywhere, or only for this team?
- Am I describing how it works, or how it worked once?
- Would I bet on this next year?

### When the obvious answer is wrong

**Made-up example.** A shop says "active customer". You read it as anyone with an account. The team means anyone who bought something in the last 90 days. The word looked clear, and it was not.

## Keep apart

- What the source says, and what you worked out. A formula shows **how**. It does not show **why**.
- A rule, and a habit. The same layout in five reports may only be a template.
- How the business works (**business**), and what happened once (**event**).

## What you may have missed

- Exceptions that everybody knows and nobody wrote down.
- A change of meaning in the middle of the year.
- Another team that uses the same word for something else.

## What it connects to

A metric `uses` terms, tables and other metrics. A business note `explains` a metric, and is `learned_from` events.

## How long it lasts

Until someone changes the rule. Keep the old one for the periods it applied to. Check a business note again when a new event goes against it.

## Compare with the brain

Search with the words people really use. If a note exists, correct it and do not add a second one.

## Ask a person when

Two official sources disagree, nobody owns the definition, or a typed-in number has no reason.

## Finished when

You can give the meaning, the source, who it helps, the dates it applies to and one case where it does not apply. Anything missing is written down as unknown.

An authoritative definition may need only one source. Check scope and revision before treating it as current. Compare with the current subject and return no change if already covered. Stage any proposed text privately for review.

## What to write, and where

A note for `brain/<company>/notes/knowledge/`. Do not copy numbers people can already look up.

## How it will be tested

Give a fresh agent a number it has not seen. It should do the sum correctly, name the source, and refuse a case where the definition does not apply.
