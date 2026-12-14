---
name: check-draft
description: Review a draft before it is sent, and test the claim that could lead to a wrong decision. Use when someone asks to review, check or challenge a draft.
---

# Check a draft

**The job:** find the sentence that could lead readers to a wrong decision, and test it.

**The result:** a one-page note for the reviewer. You do not edit the draft.

## Steps

1. **Read the draft and the team's `brief.md`.** Write down the period, the deadline and the files you may use.
2. **Check the numbers.** Compare the draft with the files behind it.
3. **Pick the claim that matters most.** Ask of each sentence, "If this is wrong, what bad decision follows?"
4. **Look up the team's lessons:**

   ```bash
   python3 code/tools/brain.py find --task NAME-OF-THE-REPORT
   ```

5. **Test the claim.** Open the source that could prove it wrong.
6. **Ask one more question only if the answer could change the decision.** Then stop.

## What to hand over

- **The sentence under review:** copy it
- **What the sources prove:** with the file and place
- **What they do not prove**
- **Safer wording:** a sentence the team can defend
- **Open questions:** who can answer, by when
- **Lessons used:** the name and version of each note, or "none"

If the draft is already clear and supported, say: "No important problem found in the checks I completed." List those checks.

If a file is missing, say that first. Missing proof is not the same as no problem.

## Do not

- Read `learning-runs/`, the ledger or `test-answers/`.
- Hunt for small mistakes to fill the page.
- Reject a good claim when the proof is there.
- Change the draft, a source file or a note.
