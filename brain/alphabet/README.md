# Alphabet

A real run of the skill, on public documents. **This is not investment advice.** It shows how the skill learns.

## What happened

The skill learned from three earnings calls, made a prediction, and then opened the fourth call. One idea failed, so it is not used. Read [LR-101](learning-runs/LR-101/run.md). It takes five minutes.

## What is here

| Open | To see |
|---|---|
| [The map](notes/graph.md) | How 17 notes connect |
| [The list](notes/index.md) | Every note in one line |
| [LR-101](learning-runs/LR-101/run.md) | The run, from the question to the result |
| [The results table](../../examples/alphabet/README.md) | The numbers behind the notes |

## Before you use these notes

- **They are drafts.** No person has checked them. The search leaves them out unless you add `--drafts`.
- **They stop in February 2026.** The results table goes to Q3 2026, but the 2026 calls have not been read.
- Only the CFO's prepared remarks were read, and not the questions from analysts.

```bash
python3 code/tools/brain.py --company alphabet find --task quarterly-review --date 2026-12-14 --comparison latest_only --drafts
```

To approve a note, check it against its sources. Then run this with your own name:

```bash
python3 code/tools/brain.py --company alphabet approve brain/alphabet/notes/knowledge/operating-margin.md --by human:YOUR-NAME
```

The notes it connects to must be approved first.
