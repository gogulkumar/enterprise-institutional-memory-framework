# Practice cases

Did the agent learn the lesson, or did it only copy the edit? Try it on a new case.

## The cases

| Case | Files |
|---|---|
| 1 | [case-1](case-1/) |
| 2 | [case-2](case-2/) |
| 3 | [case-3](case-3/) |
| 4 | [case-4](case-4/) |

## How to run a fair try

1. Make two clean copies, outside this repo:

   ```bash
   python3 code/tools/brain.py trial brain/sample-company/learning-runs/LR-042 ../headline-trial
   ```

   Copy `a` has today's brain. Copy `b` has the [proposed note](../../../brain/sample-company/learning-runs/LR-042/proposed.md). Neither copy has the answers or the learning runs.
2. Open a fresh agent session inside copy `a`, and another inside copy `b`.
3. Say the same thing in both: **"Follow the weekly-commentary skill. Draft the weekly forecast commentary for cases/case-1."** Do not mention limits.
4. Give both drafts to a reviewer. Do not say which is which.
5. The reviewer compares them with the [answer key](answers/answer-key.md).
6. Do the same for the other cases. Run each one more than once.

These cases are for practice. They are public, so a good result here is a good sign, not proof.
