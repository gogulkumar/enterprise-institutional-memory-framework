---
type: Learning guide
title: How to learn the steps of a job
description: Use when the agent did not know how to do a piece of work, or did the steps wrongly.
---

# How to learn the steps of a job

**Goal:** write steps that another person can follow and get the same, checked result.

## What this is

A playbook supplies a method. An investigation playbook helps choose the next discriminating question, evidence, branch and stopping point. An execution playbook carries out selected calculations or construction with checks. The importance of a finding and what to communicate remain judgment. Keep these roles distinct even when one coherent playbook combines them.

Use optional `x-brain.playbook_role: investigation`, `execution` or `mixed` on existing `kind: steps` notes. Older notes remain valid. A missing exact playbook does not remove the task agent's ability to reason from permitted evidence and verify a temporary method.

## Proof you need

Two or more finished examples, the files they started from, and any notes or queries from the work.

## How to investigate

1. List what must be ready before step 1. Which file, which version, which access?
2. Follow one supported example from start to end. Record observed actions; a finished output alone does not establish the hidden investigation path or rationale.
3. Compare another example and a counterexample. Identify which observation activates a branch, what evidence could disconfirm it and when further work would not change the answer. Unobserved rationale remains a candidate, not established team practice.
4. Find the checks. How did people know the result was right?
5. Find what went wrong before. What did they do when a file was late or the totals did not match?
6. Ask if there is a simpler way, or if a fixed check or script should do it.

## Questions to ask yourself

- Could someone follow this without asking me anything?
- Which step would a tired person skip?
- What happens if I do the steps in a different order?
- Does this still work when a file is missing?

### When the obvious answer is wrong

**Made-up example.** Five people change one number by hand, so it must be a step. But it fixed an old error that no longer exists. Copying the step would add a new error.

## Keep apart

- A step that is needed, and a step that is only a habit.
- A manual fix made on purpose, and a forgotten one. Never copy a typed-in number until you know why it is there.

## What you may have missed

- Steps people do without noticing, such as refreshing a file.
- A step that needs someone's approval.
- What was included in the finished work only because of a special case.

## What it connects to

It `checks` metrics, tables or joins. It `uses` knowledge and judgment. It can be `learned_from` an event that went wrong.

## How long it lasts

Until a tool, a file or a rule in it changes. Check it again when someone skips a step and the result is still right.

## Compare with the brain

Can an existing playbook be extended? If the steps are right but were skipped, fix the job instructions.

## Ask a person when

A step needs approval, a manual fix has no reason, or two people do it in different ways.

## Finished when

The playbook says what you need, each step, each decision point, how to check the result, and what to do when it fails.

**"No change" is a good result.** If the brain already says it, or it happened only once, write that down and stop.

## What to write, and where

A note for `brain/<company>/notes/playbooks/`. Code and templates stay with their owner.

## How it will be tested

Give a fresh agent new files and the playbook. It should get the right result. Then take one file away. It should stop and name the missing file.
