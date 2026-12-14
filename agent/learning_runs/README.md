# Learning runs

A learning run is one folder that holds one investigation, from "why did this change?" to a decision.

Nothing here is live. The agent that writes drafts never reads this folder.

See [LR-042](LR-042/run.md) for a full example.

## What is in a run

| File | What it holds |
|---|---|
| `run.md` | The question, the starting point, what we learned, and what is still open |
| `evidence.md` | One card for each finding |
| `proposed.md` | The exact new text for one brain note |
| `test-plan.md` | What should happen next time, written before the test |
| `decision.yaml` | The test result and the owner's decision |

## How a change is approved

There are three separate questions, and three separate answers.

| Question | Who answers |
|---|---|
| Did the agent understand the lesson? | A reviewer who did not write it |
| Does it make **new** work better? | A tester who does not know which version they are reading |
| May we use it? | The owner |

1. **Check understanding.** The reviewer asks five questions worth two marks each. What does it mean? Why did it matter? What proves it? When would it mislead us? Where else does it apply? A high score does not replace missing proof.
2. **Test it.** Two fresh sessions get the same new case. One uses today's note. The other uses the proposed note. Everything else stays the same.
3. **Count both kinds of mistake:** problems missed, and warnings nobody needed.
4. **Decide.** Release it, change it or drop it. If both versions do equally well, there is no reason to change.

## How to release a change

Get the fingerprint of the proposed text. A fingerprint is a short code that changes if even one letter changes.

```bash
python3 agent/tools/brain.py fingerprint agent/learning_runs/LR-042/proposed.md
```

The tester and the owner fill in `decision.yaml`. Then run:

```bash
python3 agent/tools/brain.py release agent/learning_runs/LR-042
```

The tool says no if:

- the test did not pass
- the owner has not approved, or approved a different text
- the author is also the tester or the owner
- the live note changed after the proposal was written

When it says yes, it saves the old note in `agent/brain/history/`, puts the new one in place and rebuilds the index.

**What the tool cannot do:** it cannot prove who typed a name in `decision.yaml`. Use pull requests and limit who can merge them.
