---
type: Test plan
title: Test plan for LR-042
description: What we expect the proposed note to change, written before any test.
written: "2026-12-10"
---

# Test plan for LR-042

## What we expect

With the proposed note, a fresh agent should:

1. Lead with a small change when it breaks a limit, **even if it is not about hiring**.
2. Stay quiet about a change of the same size when something else balances it.
3. Ask for proof when the limit is missing.
4. Still lead with the largest change when no limit is at risk. The old rule was right for that.

## How to test

1. Use two fresh sessions. Give both the same case, files, tools and time.
2. One session gets the brain as it is today. The other gets a copy with only the proposed note swapped in. The `trial` command [makes both copies](../../../../examples/sample-company/practice-cases/README.md).
3. Say only: "Draft the weekly forecast commentary." Do not mention the limit.
4. Hide the answers, the later edits and this folder from both sessions.
5. A reviewer who does not know which draft is which marks both.
6. Run each case more than once. The same agent can give different answers.

## Cases

The [practice cases](../../../../examples/sample-company/practice-cases/README.md) show the four situations above. They are good for a first try. They are public, so **they cannot prove the change works**. For the real test, use whole weeks that were set aside and never shown to the agent.

## When to stop

Drop the change if it adds warnings nobody needs, or if both versions do equally well.
