---
name: compare-review
description: Compare a draft with the version a person reviewed, and decide if there is anything to learn. Use when a reviewed version arrives, before any learning starts.
---

# Compare a draft with its reviewed version

**The job:** find out why the two are different. Most differences need no learning.

**The result:** one line for each difference, and where it goes next. You do not write a lesson here.

## Before you start

Check that a person **confirmed** the version as reviewed. A newer file is not enough. If nobody confirmed it, stop and say so.

Use the draft that was sent, the reviewed version, and what people knew on that day.

## Steps

1. Establish what the original permitted evidence supports, preserving its availability cutoff; then list consequential differences from the confirmed reviewed version.
2. Search the brain for a note that explains it:

   ```bash
   python3 code/tools/brain.py find --task NAME-OF-THE-REPORT
   ```

3. For each consequential choice, identify the evidence available then, what the draft conveyed, what the reviewer conveyed and what each could support. Include correct choices, qualifications and omissions even if wording stayed the same.
4. Trace the outcome through source availability, interpretation, investigation, selection and writing. A missed note may have been inaccessible, irrelevant or lost during handoff. Check the lookup and observable work before choosing a repair. Preserve several contributors or competing explanations where needed.
5. Mark each explanation supported, hypothesis or unresolved. Separate later information from the original decision. Ask a targeted question only when its answer would change the remedy.

## Hand over the review

Return the finding, source location, affected decisions, evidence for each diagnosis, remaining uncertainty and next action. Include useful successes, open developments and no-change findings. A person accepting wording grants no authority to save a general rule.

For an assignment use [Turn 2](../../skill/lifecycle/turn2_comparison_and_audit.md) after freeze and pass the complete audit to [Turn 3](../../skill/lifecycle/learning_discovery.md). For a standalone comparison use [scoped learning](../../skill/SKILL.md) only where useful. Keep test answers and private records outside the task agent's reach.
