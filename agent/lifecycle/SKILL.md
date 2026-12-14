---
name: keep-memory-current
description: Review open expectations and old notes when real results arrive or a period ends. Use at quarter end, when actuals arrive, or when a brain note is past its review date.
---

# Keep the memory current

**The job:** stop old stories from being used as if they were still true.

## Steps

1. List the notes that are past their review date:

   ```bash
   python3 agent/tools/brain.py check
   ```

2. For each open expectation, ask: did it happen? Use actuals, not a newer forecast.
3. Choose one answer:

   | Answer | What to propose |
   |---|---|
   | It happened | Close it. Keep the story |
   | It did not happen | Say so. Keep what we expected and when |
   | Too early to know | Set a new review date and say why |
   | No longer matters | Retire it. Keep the history |

4. If the result shows that our **understanding** was wrong, start a [learning run](../learning_runs/README.md).

Never rewrite what people expected at the time. Every change to a note still needs a person's approval.
