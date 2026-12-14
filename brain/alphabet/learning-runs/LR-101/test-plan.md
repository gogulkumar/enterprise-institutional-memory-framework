---
type: Test plan
title: Test plan for LR-101
description: How the idea was tested on the next call.
written: "2026-12-14"
---

# Test plan for LR-101

## The test

1. Learn from the Q1, Q2 and Q3 2025 calls only.
2. Write [three predictions](prediction.md) for the Q4 2025 call, and what would prove each one wrong.
3. Save the prediction before opening the call.
4. Have a separate agent read the Q4 call. Give it neutral questions, and do not tell it what we expect.
5. Compare.

## The seal

The prediction was saved at 04:35 UTC on 14 December 2026. Its fingerprint is
`08a6c29d6c7dd36711b28f9601fc515bdae3341fb0d64e072b122d74f1e51fae`.

If one letter changes, the fingerprint changes. You can check it:

```bash
python3 code/tools/brain.py fingerprint brain/alphabet/learning-runs/LR-101/prediction.md
```

This shows that the text did not change. It cannot prove when it was written.

## What decides the result

If the second prediction is wrong, the idea is not used. One clear case against it is enough, because the idea says "when the direction changes", without exceptions.
