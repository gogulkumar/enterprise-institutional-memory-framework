---
name: draft-challenge
description: Review a forecast draft before a meeting and test the claims that could lead to a wrong decision. Use when someone asks to review, check or challenge a forecast draft.
---

# Challenge a forecast draft

**The job:** find the sentence that could lead leaders to a wrong decision, and test it.

**The result:** a one-page note for the reviewer. You do not edit the draft.

## Steps

1. **Read the draft and the job.** Write down the quarter, the deadline, the files you may use and the forecasts you may compare.
2. **Check the sums.** Tie the draft to the tables.
3. **Pick the claim that matters most.** Ask of each sentence, "If this is wrong, what bad decision follows?"
4. **Look up the team's guidance.** Run this from the repo root, with the date of the review:

   ```bash
   python3 code/tools/brain.py find --task draft-challenge --date 2026-12-14 --comparison forecast_vs_forecast
   ```

   Open each note that could change your answer.
5. **Test the claim.** Open the source that could prove it wrong.
6. **Ask one more question only if the answer could change the decision.**
7. **Stop** when the stopping note in the brain says so.

## What to hand over

- **The sentence under review:** copy it
- **What the numbers prove:** the amount, with file and row
- **What they do not prove**
- **Safer wording:** a sentence the team can defend
- **Open questions:** who can answer, by when
- **Guidance used:** the name and version of each note that changed your review, and what it changed

If the draft is already clear and supported, say: "No important problem found in the checks I completed." List those checks.

If a file is missing, say that first. Missing evidence is not the same as no problem.

## Do not

- Read anything in `learning-runs/`, the ledger, `code/test-answers/` or any answer key.
- Hunt for small mistakes to fill the page.
- Reject a real saving when the proof is there.
- Change the draft, the forecast or a brain note.
